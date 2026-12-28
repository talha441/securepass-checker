#!/usr/bin/env python3
"""SecurePass Checker — local password strength analysis."""
import argparse, getpass, json, math, re, string, sys
COMMON={"password","123456","123456789","qwerty","abc123","111111","iloveyou","admin","letmein","bangladesh","dhaka","football","monkey","dragon"}
SEQUENCES=["abcdefghijklmnopqrstuvwxyz","0123456789","qwertyuiop","asdfghjkl","zxcvbnm"]
def entropy_bits(p):
    pool=sum([26 if any(c.islower() for c in p) else 0,26 if any(c.isupper() for c in p) else 0,10 if any(c.isdigit() for c in p) else 0,32 if any(c in string.punctuation for c in p) else 0,20 if any(c.isspace() for c in p) else 0])
    return round(len(p)*math.log2(pool),1) if pool else 0.0
def analyze(p):
    tips=[]; score=0
    if len(p)>=8: score+=15
    if len(p)>=12: score+=20
    if len(p)>=16: score+=15
    classes=sum([any(c.islower() for c in p),any(c.isupper() for c in p),any(c.isdigit() for c in p),any(c in string.punctuation for c in p)])
    score+=classes*8
    if len(p)<12: tips.append("Use at least 12 characters; 16+ is better.")
    if classes<3: tips.append("Mix uppercase, lowercase, numbers and symbols.")
    low=p.lower()
    if low in COMMON or any(w in low for w in COMMON if len(w)>5): score-=35; tips.append("Avoid common words and well-known passwords.")
    if re.search(r"(.)\1{2,}",p): score-=12; tips.append("Avoid repeated characters like aaa or 111.")
    if any(s in low or s[::-1] in low for s in SEQUENCES for s in [s[i:i+4] for i in range(len(s)-3)]): score-=15; tips.append("Avoid sequences and keyboard walks like abcd, 1234 or qwerty.")
    if re.search(r"(19|20)\d{2}",p): score-=8; tips.append("Avoid years and personal dates.")
    score=max(0,min(100,score)); bits=entropy_bits(p)
    grade="Excellent" if score>=85 else "Strong" if score>=70 else "Fair" if score>=50 else "Weak" if score>=30 else "Very weak"
    return {"score":score,"grade":grade,"entropy_bits":bits,"length":len(p),"character_classes":classes,"tips":tips or ["Good password hygiene. Use a unique password and enable two-factor authentication."]}
def main():
    ap=argparse.ArgumentParser(description="Check password strength locally"); ap.add_argument("--json",action="store_true"); a=ap.parse_args()
    p=getpass.getpass("Enter password (hidden): ")
    if not p: print("No password entered."); return 2
    r=analyze(p)
    if a.json: print(json.dumps(r,indent=2))
    else:
        print(f"\nScore: {r['score']}/100  Grade: {r['grade']}  Entropy: ~{r['entropy_bits']} bits")
        print("Tips:"); [print(f" - {t}") for t in r['tips']]
    return 0
if __name__=="__main__": sys.exit(main())
