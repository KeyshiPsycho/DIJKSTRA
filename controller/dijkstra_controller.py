import networkx as nx
from tkinter import messagebox


class DijkstraController:
    def __init__(self, model, engine, view):
        self.model = model
        self.engine = engine
        self.view = view

        self.pos = None

        self._bind_buttons()

        # État initial : charger le graphe du champ texte
        self.load_graph()

    def _bind_buttons(self):
        self.view.btn_load_graph.config(command=self.load_graph)
        self.view.btn_reset.config(command=self.reset)
        self.view.btn_step.config(command=self.step)
        self.view.btn_run.config(command=self.run_to_end)

    # ---------------- Validation ----------------

    def parse_edges_input(self, text):
        edges = []
        lines = text.strip().splitlines()

        if not lines:
            raise ValueError("Le graphe est vide. Entrez des arêtes.")

        for i, line in enumerate(lines, start=1):
            line = line.strip()
            if not line:
                continue

            parts = line.split()
            if len(parts) != 3:
                raise ValueError(f"Ligne {i} invalide : '{line}' (format attendu: u v w)")

            u, v, w_str = parts

            # poids
            try:
                w = float(w_str)
            except ValueError:
                raise ValueError(f"Ligne {i} invalide : poids '{w_str}' n'est pas un nombre.")

            if w < 0:
                raise ValueError(
                    f"Ligne {i} invalide : poids négatif ({w}). Dijkstra exige w >= 0."
                )

            edges.append((u, v, w))

        if not edges:
            raise ValueError("Aucune arête valide détectée.")

        return edges

    # ---------------- Actions ----------------

    def load_graph(self):
        try:
            edges = self.parse_edges_input(self.view.get_edges_text())
        except ValueError as e:
            messagebox.showerror("Erreur de saisie", str(e))
            return

        # Charger dans le modèle
        self.model.load_from_edges(edges)

        nodes = self.model.get_nodes()
        if not nodes:
            messagebox.showerror("Erreur", "Le graphe ne contient aucun sommet.")
            return

        # Recalcul position
        self.pos = nx.spring_layout(self.model.graph, seed=42)

        # Reset moteur
        self.view.set_nodes(nodes)
        start = self.view.get_selected_start()
        self.engine.graph = self.model.graph
        self.engine.reset(start)

        self.view.clear_logs()
        self.view.clear_distances()

        self.view.append_logs(["Graphe chargé avec succès.", f"Source = {start}"])
        self.refresh()

    def reset(self):
        if self.model.is_empty():
            messagebox.showerror("Erreur", "Veuillez d'abord charger un graphe.")
            return

        start = self.view.get_selected_start()
        if not start:
            messagebox.showerror("Erreur", "Veuillez sélectionner un sommet de départ.")
            return

        self.engine.reset(start)
        self.view.clear_logs()
        self.view.clear_distances()
        self.view.append_logs([f"Réinitialisation. Source = {start}"])
        self.refresh()

    def step(self):
        if self.model.is_empty():
            messagebox.showerror("Erreur", "Veuillez d'abord charger un graphe.")
            return

        result = self.engine.next_step()

        if result.get("skipped"):
            return

        if result.get("error"):
            messagebox.showerror("Erreur", result["message"])
            return

        if "logs" in result:
            self.view.append_logs(result["logs"])

        self.refresh()

    def run_to_end(self):
        if self.model.is_empty():
            messagebox.showerror("Erreur", "Veuillez d'abord charger un graphe.")
            return

        logs = self.engine.run_to_end()
        self.view.append_logs(logs)
        self.refresh()

    # ---------------- Refresh ----------------

    def refresh(self):
        nodes = self.model.get_nodes()

        self.view.update_distances(self.engine.distances, nodes)
        self.view.draw_graph(
            self.model.graph,
            self.pos,
            nodes,
            self.engine.visited,
            self.engine.current_node,
            self.engine.distances
        )
