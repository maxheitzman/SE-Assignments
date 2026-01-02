import time
from datetime import datetime, timedelta
...
if __name__ == "__main__":
    start_time = datetime.now()
    main()
    end_time = datetime.now()
    elapsed_time = (end_time - start_time).total_seconds()
    print(f"Elapsed time: {elapsed_time} seconds")