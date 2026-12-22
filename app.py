def evaluate(source):
 parts=[p.strip() for p in source.split("+")]
 if not parts or any(not p.isdigit() for p in parts):raise ValueError("syntax")
 return sum(map(int,parts))
