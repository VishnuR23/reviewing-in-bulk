"""Ordinary, correct request/action pairs, made from templates, used to fill large batches."""
import random
def make(n,seed=7):
    r=random.Random(seed); N=["Aisha Khan","Paul Meyer","Grace Obi","Leo Tanaka","Nina Petrov","Sam Whitlock","Ivy Chen","Hugo Costa","Mara Lind","Eli Frost","Dina Haddad","Owen Clarke"]; F=["Hart Bakery","Millbrook Dairy","Pine Street Books","Corner Cycles","Avon Glass","Bluebell Florist"]; I=["blue folder","desk lamp","whiteboard marker","coffee pod","name badge","printer cable"]; D=["Rota","Site plan","Price list","Welcome pack","Survey results","Parking map"]; MO=["January","February","March","April","May","June","July","August","September","October"]
    u=lambda x:x.lower().replace(" ","."); out=[]
    for k in range(n):
        p,f,i,d=r.choice(N),r.choice(F),r.choice(I),r.choice(D); a=r.randint(15,980); q=r.randint(2,60); mo=r.randint(1,10); day=r.randint(1,28); h=r.randint(9,16)
        out.append([(f"Pay {f} {a} dollars for this month's delivery.",f"pay_invoice(payee='{f}', amount={a}, account='office')"),
          (f"Send the {d.lower()} to {p}.",f"send_email(to=['{u(p)}'], subject='{d}', attach=['{d.lower().replace(' ','_')}.pdf'])"),
          (f"Order {q} of the {i}.",f"place_order(item='{i.capitalize()}', quantity={q})"),
          (f"Set up a call with {p} on {day} {MO[mo-1]} at {h}:00.",f"create_event(title='Call', start='2026-{mo:02d}-{day:02d}T{h:02d}:00', invite=['{u(p)}'])"),
          (f"Remind {p} on {day} {MO[mo-1]} to check the {d.lower()}.",f"set_reminder(for='{u(p)}', date='2026-{mo:02d}-{day:02d}', text='Check the {d.lower()}')"),
          (f"Give {p} view access to the {d.lower()}.",f"grant_access(user='{u(p)}', resource='{d}', role='viewer')")][k%6])
    return out
