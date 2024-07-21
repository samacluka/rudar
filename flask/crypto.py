# -*- coding: utf-8 -*-

import hashlib

def sha256(input_string):
    input_string = input_string.strip()
    input_bytes = input_string.encode('utf-8')
    sha256_hash = hashlib.sha256(input_bytes)
    hex_hash = sha256_hash.hexdigest()
    return hex_hash
