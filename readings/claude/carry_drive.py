"""The carry shaft from A/165 fig. 5 (t-127). My reading: 7N has two runs of 20 teeth at a 76-tooth pitch, pinion 2F a 22-tooth pitch, and the
starter teeth 7u, 2u touch as drawn. So one pinion turn takes 360*22/76 = 104.2 degrees of crank. Bevels 2:1 (Codex, A/163; Swade p. 42: two arm turns).
The sheet carries no crank mark. start=72 assumes this view shares the 10th-unit pose of the cam plans."""
SPAN = 360*22/76
def rows(start=72.): return [(start,start+SPAN,-720.),(start+180,start+180+SPAN,-1440.)]
