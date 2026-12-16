import pickle, sys
from packbuild.osm import extract
areas, _ = extract.read(sys.argv[1])
keep = [a for a in areas if a.level in (4, 5, 6)]
pickle.dump(keep, open(sys.argv[2], "wb"))
from collections import Counter
print(Counter(a.level for a in keep))
