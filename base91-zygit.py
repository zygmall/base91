#---------------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      zyg
#
# Created:     20/11/2025
# Copyright:   (c) zyg 2025
# Licence:     <your licence>
#---------------------------------------------------------------------------------------

BASE91_TABLE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!#$%&()*+,./:;<=>?@[]^_`{|}~\""

def custom_base91_encode(bindata):

    b = 0
    n = 0
    out = ''
    for count in range(len(bindata)):
        byte = bindata[count:count+1]
        b |= ord(byte)<< n  # 读入8比特  ord() 字符转ascii码
        n += 8
        if n>13:
            v = b & 8191
            if v > 88:
                b >>= 13
                n -= 13
            else:
                v = b & 16383
                b >>= 14
                n -= 14
            out += BASE91_TABLE[v % 91] + BASE91_TABLE[v // 91]
    if n:
        out += BASE91_TABLE[b % 91]
        if n>7 or b>90:
            out += BASE91_TABLE[b // 91]
    return out



def custom_base91_decode(encoded_str):
    v = -1
    b = 0
    n = 0
    out = bytearray()
    for strletter in encoded_str:
        if not strletter in BASE91_TABLE:
            continue
        c = BASE91_TABLE.index(strletter)
        if(v < 0):
            v = c
        else:
            v += c*91    # 组合两个字
            b |= v << n
            n += 13 if (v & 8191)>88 else 14
            while True:
                out +=  bytes([(b & 0xFF)] )# 转换为字节
                b >>= 8
                n -= 8
                if not n>7:
                    break
            v = -1
    if v+1:
        b |= v << n
        n += 7 # 补足7位
        while n >= 8 :
            out +=  bytes([(b & 0xFF)] )# 转换为字节
            b >>= 8
            n -= 8
    return out

