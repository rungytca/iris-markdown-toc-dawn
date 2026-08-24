"""iris-markdown-toc-dawn tool for profile 0012."""

PROJECT = "iris-markdown-toc-dawn"
PROFILE = "0012"

def build_toc(headings):
    return "\n".join(f"- {heading}" for heading in headings)

if __name__ == "__main__":
    print(build_toc(["overview", PROJECT, PROFILE]))
