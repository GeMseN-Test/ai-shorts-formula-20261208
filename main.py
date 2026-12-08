import os

ENTRY = (
    "0-2s:06:00 alarm macro,wallet+$47,'AI farmed while I slept-then broke' "
    "loop=break.Cap word-pop Montserrat70 center,yellow$/time,red fail."
    "2-8:02/03:30/05;8 rehook04:12;8-22 fail;22-27 balance;"
    "27-30'Tomorrow:double/dead?'>alarm.Veo3 9:16,11Labs1.1x,CapCut,cut1.5s."
    "Lock,swap$/fail/?"
)


def main():
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
