# Ask32814.py
"""
main.py
Μέρος 3: Κύριο Πρόγραμμα (UI menu)
"""

from Ask22814 import verify_file_integrity
from Ask12814 import calculate_file_hash
import sys

# -----------------------------------------------------------------------------
def main():
    """
    CLI διεπαφή για υπολογισμό ή επαλήθευση hash αρχείου.
    Ο χρήστης επιλέγει αλγόριθμο και λειτουργία (Compute/Verify).
    """
    print("Εργαστηριακή Άσκηση - Έλεγχος Ακεραιότητας Αρχείων")
    # Εμφάνιση επιλογών αλγορίθμων
    print("Επιλέξτε αλγόριθμο κατακερματισμού:")
    print(" 1. MD5")
    print(" 2. SHA-1")
    print(" 3. SHA-256")
    print(" 4. SHA3-256")
    choice = input("Επιλογή (1-4): ").strip()
    # Χάρτης επιλογών σε συμβολοσειρές αλγορίθμων
    alg_map = {'1':'MD5','2':'SHA-1','3':'SHA-256','4':'SHA3-256'}
    algorithm = alg_map.get(choice)
    if not algorithm:
        print("Άκυρη επιλογή αλγορίθμου.")
        sys.exit(1)

    # Ζητούμε διαδρομή αρχείου
    file_path = input("Εισάγετε τη διαδρομή του αρχείου: ").strip()
    # Επιλογή λειτουργίας: υπολογισμός ή επαλήθευση
    print("1: Υπολογισμός hash")
    print("2: Επαλήθευση ακεραιότητας έναντι γνωστής hash τιμής")
    mode = input("Επιλογή λειτουργίας (1-2): ").strip()

    try:
        if mode == '1':
            # Υπολογισμός hash: εκτύπωση αποτελέσματος
            h = calculate_file_hash(file_path, algorithm)
            print(f"Hash ({algorithm}): {h}")
        elif mode == '2':
            # Ζητούμε την αναμενόμενη τιμή για verify
            expected = input("Εισάγετε την αναμενόμενη hash τιμή: ").strip()
            if verify_file_integrity(file_path, expected, algorithm):
                print("Επιτυχής επαλήθευση: Ακεραιότητα ΟΚ.")
            else:
                print("Αποτυχία επαλήθευσης: Το αρχείο έχει τροποποιηθεί ή το hash δεν ταιριάζει!")
        else:
            print("Άκυρη επιλογή λειτουργίας.")
    except FileNotFoundError:
        # Χειρισμός περίπτωσης που δεν υπάρχει το αρχείο
        print("Σφάλμα: Το αρχείο δεν βρέθηκε.")
    except ValueError as e:
        # Για μη υποστηριζόμενο αλγόριθμο ή άλλα σφάλματα
        print(f"Σφάλμα: {e}")

if __name__ == '__main__':
    main()