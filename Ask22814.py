# Ask22814.py
"""
integrity.py
Μέρος 2: Επαλήθευση Ακεραιότητας (verify_file_integrity)
"""

from Ask12814 import calculate_file_hash, secure_hash_compare
import os

# -----------------------------------------------------------------------------
# Μέρος 2: Επαλήθευση Ακεραιότητας
# Η verify_file_integrity ελέγχει αν η τρέχουσα hash τιμή
# ταιριάζει με την αναμενόμενη (expected) τιμή.
# -----------------------------------------------------------------------------
def verify_file_integrity(file_path, expected_hash, algorithm='sha256'):
    """
    Ελέγχει αν η αρχική hash τιμή (expected_hash) ταιριάζει με την
    τρέχουσα hash τιμή του αρχείου (file_path).

    Args:
        file_path (str): Διαδρομή προς το αρχείο
        expected_hash (str): Αναμενόμενη hash τιμή
        algorithm (str): Αλγόριθμος κατακερματισμού

    Returns:
        bool: True αν ταιριάζουν, False διαφορετικά

    Raises:
        FileNotFoundError: Αν το αρχείο δεν υπάρχει
        ValueError: Αν ο αλγόριθμος δεν υποστηρίζεται
    """
    # Έλεγχος ύπαρξης αρχείου για ασφαλή λειτουργία
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"Το αρχείο δεν βρέθηκε: {file_path}")
    # Υπολογισμός τρέχουσας hash τιμής
    computed = calculate_file_hash(file_path, algorithm)
    # Συγκρίνουμε με την αναμενόμενη, ασφαλώς
    return secure_hash_compare(computed, expected_hash)