name: School Closure Watch

on:
  schedule:
    # Daily digest at 09:00 Beijing (01:00 UTC)
    - cron: "0 1 * * *"
    # Hourly scan (lightweight)
    - cron: "5 * * * *"
  workflow_dispatch: {}

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
        - run: pip install requests feedparser pytz
        - name: Hourly scan
        if: ${{ github.event.schedule == '5 * * * *' || github.event_name == 'workflow_dispatch' }}
        env:
          TELEGRAM_BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
          WINDOW_HOURS: "2"     # look-back window for the hourly run
          MODE: "hourly"
        run: python scripts/school_watch.py
      - name: Daily digest (09:00 CST)
        if: ${{ github.event.schedule == '0 1 * * *' }}
        env:
          TELEGRAM_BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
          WINDOW_HOURS: "26"    # look-back window for the daily run
          MODE: "daily"
        run: python scripts/school_watch.py
