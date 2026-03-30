def has_assignment_in_if(code: str) -> bool:
    """
    if condition lo single '=' unda ani check chestundi
    """
    return "if" in code and "=" in code and "==" not in code


def fix_if_condition(code: str) -> str:
    """
    if s = rev:  --->  if s == rev:
    """
    lines = code.split("\n")
    fixed_lines = []

    for line in lines:
        if line.strip().startswith("if ") and "=" in line and "==" not in line:
            fixed_lines.append(line.replace("=", "==", 1))
        else:
            fixed_lines.append(line)

    return "\n".join(fixed_lines)


def optimize_code(code: str):
    optimized = code

    
    optimized = optimized.replace("== None", "is None")

   
    if has_assignment_in_if(optimized):
        optimized = fix_if_condition(optimized)

   
    lines = optimized.splitlines()
    cleaned = [line.rstrip() for line in lines if line.strip() != ""]
    optimized = "\n".join(cleaned)

    return optimized