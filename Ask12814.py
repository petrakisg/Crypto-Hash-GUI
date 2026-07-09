# Ask12814.py
"""
hash_utils.py
Μέρος 1: Βασική Λειτουργικότητα (calculate_file_hash)
Μέρος 4: Ασφαλής σύγκριση hash (secure_hash_compare)
"""

import hashlib
import hmac

# -----------------------------------------------------------------------------
# Μέρος 1: Βασική Λειτουργικότητα
# Η συνάρτηση calculate_file_hash υπολογίζει την τιμή hash ενός αρχείου
# με τον αλγόριθμο που ορίζει ο χρήστης (π.χ. MD5, SHA-1, SHA-256, SHA3-256).
# Διαβάζει το αρχείο σε μπλοκ 64KB (65536 bytes) για αποδοτικότητα και οικονομία μνήμης.
# -----------------------------------------------------------------------------
def calculate_file_hash(file_path, algorithm='sha256'):
    """
    Υπολογίζει την τιμή hash ενός αρχείου χρησιμοποιώντας τον
    καθορισμένο αλγόριθμο.

    Args:
        file_path (str): Διαδρομή προς το αρχείο
        algorithm (str): Ο αλγόριθμος hash (προεπιλογή: 'sha256')

    Returns:
        str: Η hex τιμή του hash

    Ρaises:
        ValueError: Αν ο αλγόριθμος δεν υποστηρίζεται από hashlib
        FileNotFoundError: Αν το αρχείο δεν βρεθεί ή δεν επιτρέπεται ανάγνωση
    """
    # Προεπεξεργασία αλγορίθμου (ενοποίηση συμβόλων, πεζά):
    algo = algorithm.lower().replace('-', '')
    try:
        # Δημιουργία αντικειμένου hasher από hashlib
        hasher = getattr(hashlib, algo)()
    except AttributeError:
        # Αποτυχία: ο αλγόριθμος δεν υπάρχει
        raise ValueError(f"Μη υποστηριζόμενος αλγόριθμος: {algorithm}")

    # Άνοιγμα αρχείου σε δυαδική λειτουργία για streaming
    with open(file_path, 'rb') as f:
        # Επαναλαμβάνουμε έως ότου η f.read επιστρέψει b''
        for chunk in iter(lambda: f.read(65536), b''):
            hasher.update(chunk)  # Ενημέρωση του hash με κάθε κομμάτι
    # Επιστρέφουμε την τελική hex αναπαράσταση
    return hasher.hexdigest()


# -----------------------------------------------------------------------------
# Μέρος 4: Ασφαλής Σύγκριση Hash (secure_hash_compare)
# Για αποφυγή επιθέσεων χρονισμού, χρησιμοποιούμε μια συνάρτηση που
# συγκρίνει δύο συμβολοσειρές σε σταθερό χρόνο (constant-time).
# -----------------------------------------------------------------------------
def secure_hash_compare(hash1, hash2):
    """
    Συγκρίνει δύο hash τιμές σε σταθερό χρόνο για αποφυγή επιθέσεων χρονισμού.

    Args:
        hash1 (str): Η πρώτη hash τιμή
        hash2 (str): Η δεύτερη hash τιμή

    Returns:
        bool: True αν ταιριάζουν απόλυτα, False διαφορετικά
    """
    # Έλεγχος τύπων: απαιτούμε και οι δύο τιμές να είναι συμβολοσειρές
    if not isinstance(hash1, str) or not isinstance(hash2, str):
        return False
    # H hmac.compare_digest εγγυάται constant-time σύγκριση
    return hmac.compare_digest(hash1.strip().lower(), hash2.strip().lower())
