trades = [
    ("EURUSD", 100),
    ("GBPUSD", 200),
    ("EURUSD", -50),
    ("USDJPY", 300),
    ("GBPUSD", 150),
]

def aggregate_positions(trades):
   if trades:
      dict1={}
      for x in trades:
        dict1[x[0]]=dict1.get(x[0],0)+int(x[1])
   return dict1

print(aggregate_positions(trades))