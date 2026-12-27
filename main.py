"""Your Alarm Clock Writes Your Excuse Note - one line, 159 chars (limit 200)."""
import os
TEXT="Please excuse Marcus: I rang at 7:00, 7:05, and 7:10, but he kept hitting snooze and whispering 'five more minutes' like we were negotiating a hostage release."
def main():
 assert 1<=len(TEXT)<=200
 for out in ("/output",os.path.join(os.getcwd(),"output")):
  try:
   os.makedirs(out,exist_ok=True); open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT); print(len(TEXT)); return
  except OSError: continue
 raise SystemExit("no output")
if __name__=="__main__": main()
