import ast

code = """
user_id = request.args.get("id")
query = f"SELECT * FROM users WHERE id = {user_id}"
cursor.execute(query)
"""

tree = ast.parse(code)

print(ast.dump(tree, indent=4))

