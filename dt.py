import fcntl, os, struct, sys
v = int(sys.argv[1])
fd = os.open("/dev/xiaomi-touch", os.O_RDWR)
buf = bytearray(struct.pack("4i", 0, 14, v, 0))
try:
    fcntl.ioctl(fd, 0x5400, buf)
    print("ok", struct.unpack("4i", buf))
except Exception as e:
    print("err", e)
