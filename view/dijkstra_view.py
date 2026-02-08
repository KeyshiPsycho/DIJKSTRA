import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx


class DijkstraView:
    def __init__(self, root):
        self.root = root
        self.root.title("Dijkstra - Application complète (MVC)")
        self.root.geometry("1250x700")

        self.start_node = tk.StringVar(value="")

        self._build_layout()

    def _build_layout(self):
        self.left_frame = ttk.Frame(self.root, padding=10)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)

        self.right_frame = ttk.Frame(self.root, padding=10)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # ----------- Entrée du graphe -----------
        ttk.Label(self.left_frame, text="Entrer les arêtes (u v w):", font=("Segoe UI", 11, "bold")).pack(anchor="w")

        self.edges_box = tk.Text(self.left_frame, height=12, width=45)
        self.edges_box.pack(fill=tk.X, pady=5)

        self.edges_box.insert(tk.END,
                              "A B 4\nA C 2\nB C 5\nB D 10\nC E 3\nE D 4\nD F 11\n")

        ttk.Button(self.left_frame, text="Charger / Valider graphe").pack(fill=tk.X, pady=5)

        ttk.Separator(self.left_frame).pack(fill=tk.X, pady=10)

        # ----------- Choix start -----------
        ttk.Label(self.left_frame, text="Sommet de départ :", font=("Segoe UI", 11)).pack(anchor="w")
        self.combo = ttk.Combobox(self.left_frame, textvariable=self.start_node, state="readonly")
        self.combo.pack(fill=tk.X, pady=5)

        self.btn_reset = ttk.Button(self.left_frame, text="Réinitialiser")
        self.btn_reset.pack(fill=tk.X, pady=5)

        self.btn_step = ttk.Button(self.left_frame, text="Étape suivante")
        self.btn_step.pack(fill=tk.X, pady=5)

        self.btn_run = ttk.Button(self.left_frame, text="Terminer (tout exécuter)")
        self.btn_run.pack(fill=tk.X, pady=5)

        ttk.Separator(self.left_frame).pack(fill=tk.X, pady=10)

        # ----------- Logs -----------
        ttk.Label(self.left_frame, text="Infos étape :", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.info_box = tk.Text(self.left_frame, height=14, width=45)
        self.info_box.pack(fill=tk.BOTH, expand=True)

        ttk.Separator(self.left_frame).pack(fill=tk.X, pady=10)

        ttk.Label(self.left_frame, text="Distances :", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.dist_box = tk.Text(self.left_frame, height=10, width=45)
        self.dist_box.pack(fill=tk.BOTH, expand=True)

        # ----------- Figure matplotlib -----------
        self.fig, self.ax = plt.subplots(figsize=(7.5, 6.5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Bouton charger (référence)
        self.btn_load_graph = self.left_frame.winfo_children()[2]

    # ---------- getters ----------
    def get_edges_text(self):
        return self.edges_box.get("1.0", tk.END)

    def get_selected_start(self):
        return self.start_node.get()

    # ---------- setters ----------
    def set_nodes(self, nodes):
        self.combo["values"] = nodes
        if nodes:
            self.start_node.set(nodes[0])
        else:
            self.start_node.set("")

    # ---------- UI actions ----------
    def clear_logs(self):
        self.info_box.delete("1.0", tk.END)

    def clear_distances(self):
        self.dist_box.delete("1.0", tk.END)

    def append_logs(self, lines):
        for line in lines:
            self.info_box.insert(tk.END, line + "\n")
        self.info_box.see(tk.END)

    def update_distances(self, distances, nodes):
        self.dist_box.delete("1.0", tk.END)
        for n in sorted(nodes):
            d = distances.get(n, float("inf"))
            d_str = "∞" if d == float("inf") else str(d)
            self.dist_box.insert(tk.END, f"{n} : {d_str}\n")

    def draw_graph(self, G, pos, nodes, visited, current_node, distances):
        self.ax.clear()

        node_colors = []
        for n in nodes:
            if n == current_node:
                node_colors.append("orange")
            elif n in visited:
                node_colors.append("lightgreen")
            else:
                node_colors.append("lightgray")

        nx.draw(
            G, pos, ax=self.ax,
            with_labels=True,
            node_color=node_colors,
            node_size=1800,
            font_size=12,
            arrows=True
        )

        edge_labels = {(u, v): G[u][v]["weight"] for u, v in G.edges()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=self.ax)

        for n, (x, y) in pos.items():
            d = distances.get(n, float("inf"))
            d_str = "∞" if d == float("inf") else str(d)
            self.ax.text(x, y - 0.08, f"d={d_str}", fontsize=10, ha="center")

        self.ax.set_title("Dijkstra - Visualisation", fontsize=14)
        self.canvas.draw()
