import vfs
import machine, rp2


# Try to mount the filesystem, and format the flash if it doesn't exist.
bdev = rp2.Flash()
try:
    fs = vfs.VfsFat(bdev)
    vfs.mount(fs, "/")
except:
    vfs.VfsFat.mkfs(bdev)
    fs = vfs.VfsFat(bdev)
    vfs.mount(fs, "/")

# Set custom volume label
try:
    fs.label("MYCUSTOM")  # Change this to whatever you want (max 11 chars)
except:
    pass

del vfs, bdev, fs