from collections import deque

# Початкова модель станів із PlantUML: (з_стану, у_стан, подія)
TRANSITIONS = [
    ("[*]", "Draft", None),
    ("Draft", "Pending", "SubmitOrder"),
    ("Pending", "Paid", "PaymentReceived"),
    ("Pending", "Cancelled", "CancelByUser"),
    ("Paid", "Shipped", "DispatchGoods"),
    ("Shipped", "Delivered", "ConfirmDelivery"),
    ("Paid", "Cancelled", "RefundApproved"),
    ("Cancelled", "[END]", None),
    ("Delivered", "[END]", None),
]

def build_graph(transitions):
    graph = {}
    states = set()
    for src, dst, event in transitions:
        graph.setdefault(src, []).append((dst, event))
        states.add(src)
        states.add(dst)
    return graph, states

def audit_model(graph, states):
    # Пошук досяжних станів від [*]
    reachable = set()
    queue = deque(["[*]"])
    while queue:
        node = queue.popleft()
        if node in reachable:
            continue
        reachable.add(node)
        for nxt, _ in graph.get(node, []):
            queue.append(nxt)

    unreachable = states - reachable
    deadlocks = [s for s in states if s != "[END]" and not graph.get(s)]

    print("Недосяжні стани:", ", ".join(sorted(unreachable)) if unreachable else "відсутні")
    print("Тупикові стани:", ", ".join(sorted(deadlocks)) if deadlocks else "відсутні")

def find_all_paths(graph, start="[*]", end="[END]"):
    paths = []
    def dfs(current, state_path, event_path):
        if current == end:
            paths.append((list(state_path), list(event_path)))
            return
        for nxt, event in graph.get(current, []):
            if nxt not in state_path:  # захист від циклів
                state_path.append(nxt)
                if event:
                    event_path.append(event)
                dfs(nxt, state_path, event_path)
                if event:
                    event_path.pop()
                state_path.pop()

    dfs(start, [start], [])
    return paths

if __name__ == "__main__":
    graph, states = build_graph(TRANSITIONS)
    audit_model(graph, states)
    print("\nШляхи 0-switch:")
    for i, (st_path, ev_path) in enumerate(find_all_paths(graph), 1):
        print(f"{i}. {' -> '.join(st_path)} | Події: {', '.join(ev_path)}")