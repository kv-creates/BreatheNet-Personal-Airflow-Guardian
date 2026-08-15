import csv
def run(root):
 rooms=[('desk',650,2,1),('lab',1100,5,2),('bedroom',500,1,.7),('studio',900,3,1.4)];rows=[]
 for room,volume,people,exchange in rooms:
  risk=round(people/volume*1000/exchange,2);rows.append({'room':room,'occupants':people,'air_changes':exchange,'exposure_index':risk,'action':'VENTILATE' if risk>1.2 else 'MONITOR'})
 p=root/'artifacts/airflow_plan.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
