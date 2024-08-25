import struct

def pack_blob_data(data):
    if data == None:
        return None
    else:
        return struct.pack('{}f'.format(len(data)), *data)

def unpack_blob_data(blob):
    if blob is not None:
        try:
            length = len(blob) // struct.calcsize('f')
            format_string = '{}f'.format(length)
            unpacked_data = struct.unpack(format_string, blob)
            return list(unpacked_data)
        except struct.error as e:
            print(f"Error unpacking blob data: {e}")
            return []
    else:
        return []