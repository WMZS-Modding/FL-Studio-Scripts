from flpianoroll import *

def apply():
    count = 0
    for i in range(score.noteCount):
        if score.getNote(i).selected:
            count += 1

    if count == 0 and score.noteCount > 0:
        if not score.getNote(0).selected:
            count = 0
        else:
            count = score.noteCount

    Utils.ShowMessage(f"Selected Notes: {count}")

if __name__ == '__main__':
    apply()
