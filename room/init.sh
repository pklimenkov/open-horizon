#!/bin/sh
set -eu
umask 077
test ! -e state && test ! -e secrets || { echo "Existing room. Refusing to replace."; exit 1; }
mkdir state secrets
head -c 32 /dev/urandom > secrets/room.key
chown -R 65532:65532 state secrets
chmod 500 secrets
chmod 400 secrets/room.key
mkdir bus clock providers door
chown 65532:65532 bus clock providers door
install -d -m 700 -o 65532 -g 65532 oauth
