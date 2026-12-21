"""stored_page_check.py BUILT.html STORED.html: shows how the page the build makes relates to the page the artifact stores.
The publishing tool puts the built page inside a fixed skeleton: 531 bytes before it, 15 bytes after it. Nothing else differs.
Example: python3 stored_page_check.py v712_built.html ../../site/index.html
(Publish the BUILT page: the tool adds the skeleton itself.)"""
import hashlib, sys
built = open(sys.argv[1], 'rb').read(); stored = open(sys.argv[2], 'rb').read()
i = stored.find(built)
print('built  %d bytes  sha256 %s' % (len(built), hashlib.sha256(built).hexdigest()))
print('stored %d bytes  sha256 %s' % (len(stored), hashlib.sha256(stored).hexdigest()))
if i < 0: print('the built page is NOT inside the stored page'); sys.exit(1)
print('the built page sits inside the stored page: %d bytes before it, %d bytes after it' % (i, len(stored) - i - len(built)))
print('before:', stored[:i].decode('utf8')); print('after:', repr(stored[i + len(built):].decode('utf8')))
