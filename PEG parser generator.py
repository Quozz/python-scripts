from parsimonious.grammar import Grammar
from parsimonious.nodes import NodeVisitor;



class NumberVisitor(NodeVisitor):
    def visit_time(self, _, visited_children):
        return visited_children[0]
    def visit_time12(self, _, visited_children):
        hour, _, minute, ampm = visited_children
        return hour * 60 + minute + (12 * 60 if ampm == "pm" and hour != 12 else 0)
    def visit_time24(self, _, visited_children):
        hour, _, minute = visited_children
        return hour * 60 + minute
    def visit_minute(self, node, _):
        return int(node.text)
    def visit_hour12(self, node, _):
        return int(node.text)
    def visit_hour24(self, node, _):
        return int(node.text)
    def generic_visit(self, node, visited_children):
        return visited_children or node

def main():
    grammar = Grammar(r"""
            time = time12 / time24
            time12 = hour12 ":" minute ampm
            time24 = hour24 ":" minute
            minute = ~r"[0-5][0-9]"
            hour12 = ~r"1[0-2]|0?[1-9]"
            hour24 = ~r"2[0-3]|1[0-9]|0?[0-9]"
            ampm = "am" / "pm"
    """);
    match = grammar.parse("11:59am");
    number = NumberVisitor().visit(match); 
    print(number);

if __name__ == "__main__":  main();


