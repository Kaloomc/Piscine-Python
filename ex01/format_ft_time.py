import time
from datetime import datetime

t = time.time()
print("Seconds since January 1, 1970: " + f'{t:,.4f}' + " or " f"{t:.2e}" + " in scientific notation")
date = datetime.fromtimestamp(t)
print(date.strftime("%b %d %Y")) 