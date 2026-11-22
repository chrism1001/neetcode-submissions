class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        container = []
        evaluation = 0

        for token in tokens:
            if token == "+":
                container.append(container.pop() + container.pop())
            elif token == "-":
                x, y = container.pop(), container.pop()
                container.append(y - x)
            elif token == "*":
                container.append(container.pop() * container.pop())
            elif token == "/":
                x, y = container.pop(), container.pop()
                container.append(int(y / x))
            else:
                container.append(int(token))
            print(container)

        return container.pop()