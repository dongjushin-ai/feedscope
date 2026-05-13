import time
import schedule

from collector import main as collect


def job():
    print("=" * 50)
    print("START COLLECTING...")
    collect()
    print("DONE")
    print("=" * 50)


# 시작하자마자 1회 실행
job()

# 5분마다 반복
schedule.every(5).minutes.do(job)

print("FeedScope scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)