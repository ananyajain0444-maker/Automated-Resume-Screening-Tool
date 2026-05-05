import os

def load_resumes(folder_path):
    resumes = []
    names = []

    for file in os.listdir(folder_path):
        if file.endswith(".txt"):
            with open(os.path.join(folder_path, file), "r", encoding="utf-8") as f:
                resumes.append(f.read())
                names.append(file)

    return names, resumes


def load_job_description(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()