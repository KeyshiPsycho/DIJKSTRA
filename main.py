import tkinter as tk

from model.graph_model import GraphModel
from model.dijkstra_engine import DijkstraEngine
from view.dijkstra_view import DijkstraView
from controller.dijkstra_controller import DijkstraController


def main():
    root = tk.Tk()

    model = GraphModel()
    engine = DijkstraEngine(model.graph)
    view = DijkstraView(root)

    DijkstraController(model, engine, view)

    root.mainloop()


if __name__ == "__main__":
    main()
