import heapq


class DijkstraEngine:
    def __init__(self, graph):
        self.graph = graph
        self.reset(None)

    def reset(self, start):
        self.start = start
        self.distances = {}
        self.previous = {}
        self.visited = set()
        self.pq = []
        self.current_node = None
        self.finished = False
        self.step = 0

        if start is None:
            return

        self.distances = {n: float("inf") for n in self.graph.nodes()}
        self.distances[start] = 0

        self.previous = {n: None for n in self.graph.nodes()}
        self.visited = set()

        self.pq = [(0, start)]
        self.current_node = None
        self.finished = False
        self.step = 0

    def next_step(self):
        if self.start is None:
            return {"error": True, "message": "Aucun sommet de départ défini."}

        if self.finished:
            return {"finished": True, "message": "Algorithme terminé."}

        if not self.pq:
            self.finished = True
            return {"finished": True, "message": "File vide. Fin."}

        current_dist, current_node = heapq.heappop(self.pq)

        if current_node in self.visited:
            return {"finished": False, "skipped": True}

        self.step += 1
        self.current_node = current_node
        self.visited.add(current_node)

        logs = []
        logs.append(f"===== ETAPE {self.step} =====")
        logs.append(f"Sommet choisi : {current_node}")
        logs.append(f"Distance : {current_dist}")

        for neighbor in self.graph.successors(current_node):
            if neighbor in self.visited:
                continue

            w = self.graph[current_node][neighbor]["weight"]
            candidate = current_dist + w

            logs.append(f"Test {current_node} -> {neighbor} (poids={w})")
            logs.append(f"  candidate = {current_dist} + {w} = {candidate}")

            if candidate < self.distances[neighbor]:
                self.distances[neighbor] = candidate
                self.previous[neighbor] = current_node
                heapq.heappush(self.pq, (candidate, neighbor))
                logs.append(f"  ✅ MAJ dist[{neighbor}] = {candidate}")
            else:
                logs.append(f"  ❌ aucune MAJ")

        if len(self.visited) == len(self.graph.nodes()):
            self.finished = True
            logs.append("Tous les sommets sont visités. Terminé.")

        return {
            "finished": self.finished,
            "current_node": self.current_node,
            "visited": set(self.visited),
            "distances": dict(self.distances),
            "previous": dict(self.previous),
            "logs": logs,
        }

    def run_to_end(self):
        logs = []
        while not self.finished:
            result = self.next_step()
            if result.get("skipped"):
                continue
            if result.get("error"):
                logs.append(result["message"])
                break
            if "logs" in result:
                logs.extend(result["logs"])
        return logs
