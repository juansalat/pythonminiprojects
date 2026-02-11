def calculate_love_score(name1,name2):
    t=[];r=[];u=[];e=[]
    names=name1+name2
    for letter in names: 
        if letter==T:
            t.append(1)
        elif letter==R:
            r.append(1)
        elif letter==U:
            u.append(1)
        elif letter==E:
            e.append(1)
    true_score=[]
    l=[];o=[];v=[];e=[]
    for letter in names: 
        if letter==L:
            l.append(1)
        elif letter==O:
            o.append(1)
        elif letter==v:
            v.append(1)
        else letter==E:
            e.append(1)
        love=sum(l)+sum(o)+sum(v)+sum(e)
        love=sum(l)+sum(o)+sum(v)+sum(e)
        
