from tools.tavily_tool import tavily_search 
from tools.flight_tool import search_flights
from backend import run_travel_agent
# res = tavily_search("Best hotels in india")
# res = search_flights("Plan a 7 day trip to japan from india")

res = run_travel_agent("Plan a 7 day trip to japan from india my budget is 1 lakh rupees and i want to travel in december")
print(res["answer"])