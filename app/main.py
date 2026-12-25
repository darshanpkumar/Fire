from app.utils import clean_text,avg_score,is_pass

def main() -> None:
    sample = "My name is DARSHAN"
    scores = [10,20,30,40,50]

    print(f"Cleaned text: {clean_text(sample)}")
    print(f"Average score: {avg_score(scores)}")

    for score in scores:
        if is_pass(score):
            status = "PASS"
        else:
            status = "FAIL"
        print(f"Score {score} : {status}")

if __name__ == "__main__":
    main()