def get_data_path(filename: str) -> str:
    import os
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", filename)