"""Kitchen-table Santal 33-inspired perfume recipe entry."""

import hashlib
import os

EXPECTED_BYTES = 992
EXPECTED_SHA256 = "d9cf652a55db54b924d53ef242609b39d9a199ec59d0c363dd10e77cb953cdc1"

TEXT = """Kitchen-Table Santal, 100 g (weigh; no drops)
Perfumer's alcohol 80.0 g, sandalwood oil 6.5 g, ambroxan (ambrox) 5.0 g, cedarwood (cedar) oil 2.5 g, orris (iris) butter 1.8 g, alpha-ionone (violet) 1.5 g, cypriol (papyrus) oil 1.2 g, cardamom oil 1.0 g, leather accord 0.5 g. Total 100.0 g (20% concentrate): creamy sandalwood-ambrox core, cardamom sparkle, iris-violet powder, dry leather-papyrus-cedar edge.
1. Tare an amber bottle on a 0.01 g scale; add alcohol and ambroxan, cap, swirl, rest overnight until dissolved.
2. Add the rest, cap, shake one minute.
3. Macerate 4 weeks in a dark cupboard, shaking daily in week one, then weekly; do not judge it sooner, harsh edges soften as it cures.
4. Chill 24 hours, coffee-filter if cloudy, bottle and date-label.
Safety: patch-test first - dab inside your elbow, wait 24 hours, do not wear if red, itchy or burning. Keep off broken skin, away from eyes, flames and children; follow SDS/IFRA limits, never raise potent cardamom or leather.
"""


def main() -> None:
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(TEXT) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
