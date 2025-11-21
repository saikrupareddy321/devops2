#calculateP(A/B)givenP(A and B) andP(B)
def bayes_theorem(p_a_b,p_b):
#calculateP(A/B)=P(AandB)/P(B)
 p_a_given_b=(p_a_b)/p_b
 return p_a_given_b
#P(A and B)
p_a_b=0.03
#P(B)
p_b=0.20
#calculateP(A/B)
result=bayes_theorem(p_a_b,p_b)
#summarize
print('P(A/B)P=%.f%%'%(result*100))
