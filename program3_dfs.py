def dfs(start, goal):

    stack = [(start, [])]
    visited = set()

    while stack:

        state, path = stack.pop()

        if state == goal:
            return path + [state]

        if tuple(state) in visited:
            continue

        visited.add(tuple(state))

        i = state.index(0)
        r, c = divmod(i, 3)

        moves = [(-1,0), (1,0), (0,-1), (0,1)]

        for dr, dc in moves:

            nr, nc = r + dr, c + dc

            if 0 <= nr < 3 and 0 <= nc < 3:

                j = nr * 3 + nc

                new = state.copy()
                new[i], new[j] = new[j], new[i]

                stack.append((new, path + [state]))

    return None


start = list(map(int, input("Enter initial state: ").split()))
goal = list(map(int, input("Enter goal state: ").split()))

result = dfs(start, goal)

if result:

    print("Solution found!")

    for state in result:
        print(state[:3])
        print(state[3:6])
        print(state[6:])
        print()

    print("Total moves:", len(result) - 1)

else:
    print("No solution found") 