"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    # if start parameter is not in the graph then return None
    if start not in graph:
        return None

    # a queue follows the FIFO principle which ensures that nodes discovered earlier are processed before
    # nodes that are discovered later
    queue = deque([start])

    # tracking visited nodes to prevent revisiting nodes, which will also prevent infinite loops on cycles
    visited = {start}
    visit_order = []

    while queue:
        # remove oldest node from the front of the queue
        current_node = queue.popleft()
        visit_order.append(current_node)

        # neighbors are added to the queue in order to "schedule" them for exploration in the next level
        # BFS differs from depth-first traversal because it explores all immediate neighbors before moving
        # deeper, whereas depth-first hits the first neighbor it finds on each node and continues down that
        # path until it can't go further
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visit_order

def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    print("\n=== GRAPH STRUCTURE ===")

    # this is a graph of cities in Ireland with weighted edges. The cities are the nodes, the edges
    # are the routes connecting the cities, and the weights are approximate distances between the cities
    ireland_graph = {
        "Dublin": {"Belfast": 165, "Galway": 210, "Kilkenny": 130, "Cork": 260},
        "Belfast": {"Dublin": 165, "Galway": 305},
        "Galway": {"Belfast": 305, "Dublin": 210, "Limerick": 100},
        "Kilkenny": {"Dublin": 130, "Limerick": 120, "Cork": 150},
        "Limerick": {"Galway": 100, "Kilkenny": 120, "Cork": 100},
        "Cork": {"Dublin": 260, "Kilkenny": 150, "Limerick": 100},
    }

    print("Graph of cities in Ireland with connected neighbors and distances:")
    # display graph structure
    for nodes, neighbors in ireland_graph.items():
        print(f"{nodes}: {neighbors}")



    print("\n=== BFS TRAVERSAL ===")

    print("BFS traversal starting from Dublin:")
    print(bfs(ireland_graph, "Dublin"))

    # new city added and connected to Dublin
    ireland_graph["Killeagh"] = {"Dublin": 248, "Cork": 30}
    ireland_graph["Dublin"]["Killeagh"] = 248

    # display new traversal order
    print("\nBFS traversal starting from Dublin after adding new node:")
    print(bfs(ireland_graph, "Dublin"))


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    print("BFS traversal starting from Cork:")
    print(bfs(ireland_graph, "Cork"))

    print("\nBFS traversal starting from Letterkenney, which is not in the graph:")
    # call bsf() with a start node that doesn't exist
    print(bfs(ireland_graph, "Letterkenney"))



if __name__ == "__main__":
    main()