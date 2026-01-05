
import numpy as np

from csv import reader

def parseHeaderedCSV(it,f,frontmatter=0,delimiter=','):
    rdr = reader(it,delimiter=delimiter)
    for i in range(frontmatter):
        rdr.__next__()
    header = rdr.__next__()
    dat = dict(zip(header, np.array([r for r in rdr]).T))
    return(applyFormat(dat,f))


def loadHeaderedCSV(fn,f,frontmatter=0,delimiter=','):
    with open(fn,'r') as fle:
        dat = parseHeaderedCSV(fle,f,frontmatter=frontmatter,delimiter=delimiter)
        return(dat)

def applyFormat(x,f):
    if x is None:
        return(None)
    y = dict()
    for k,v,t in f:
        if type(v)!=list:
          y[k]=np.vectorize(t)(x[v])
        else:
          y[k]=np.array([np.vectorize(t)(x[iv]) for iv in v])
    return(y)

if __name__=="__main__":
    csvit = [
        "University of Science and Science Related Stuff- Sensor format 2.1"
        "x (m),y (m),desc\n",
        "0.61040329, 0.31642156, \"top\"",
        "0.42221461, 0.60727215, \"bottom\"",
        "0.55159858, 0.97126555, \"east\"",
        "0.49478379, 0.37951991, \"west\"",
        "0.91615209, 0.82146627, \"north\"",
        "0.0, 0.0, \"south\""
    ]
    f = [
        ("x",["x (m)","y (m)"],float),
        ("direction","desc",lambda s : bytes(s.strip(" \""),'utf8'))
    ]
    print(parseHeaderedCSV(csvit,f,1))
