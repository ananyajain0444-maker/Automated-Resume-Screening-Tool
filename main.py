from src.loader import load_resumes, load_job_description
from src.preprocessing import clean_text
from src.matcher import compute_similarity
from src.ranker import rank_candidates
from src.utils import ensure_folders, generate_images

def main():
    print("🚀 Starting Resume Screening...\n")

    ensure_folders()

    # Load
    names, resumes = load_resumes("resumes")
    print("📂 Loaded Resumes:", names)

    if len(resumes) == 0:
        print("❌ No resumes found!")
        return

    job_desc = load_job_description("data/job_description.txt")

    if not job_desc.strip():
        print("❌ Job description is empty!")
        return

    # Clean
    resumes_clean = [clean_text(r) for r in resumes]
    job_clean = clean_text(job_desc)

    # Match
    scores = compute_similarity(resumes_clean, job_clean)
    print("📊 Scores:", scores)

    # Rank
    results = rank_candidates(names, scores)

    print("\n✅ RESULTS:\n", results)

    # Save
    results.to_csv("outputs/results.csv", index=False)
    print("💾 CSV Saved")

    # Images
    generate_images(results)
    print("🖼️ Images Generated")


if __name__ == "__main__":
    main()