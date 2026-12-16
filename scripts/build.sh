#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
version=$(cat VERSION)
mkdir -p dist
grep -qx "Version: $version" package/DEBIAN/control
dpkg-deb --root-owner-group --build package "dist/grundschule-2ab_${version}_all.deb"
cp install.sh dist/install.sh
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
base="GrundSchule-2AB-installer-$version"
mkdir -p "$tmp/$base"
cp "dist/grundschule-2ab_${version}_all.deb" install.sh README.md "$tmp/$base/"
cp -a server management docs "$tmp/$base/"
(cd "$tmp/$base" && sha256sum "grundschule-2ab_${version}_all.deb" install.sh > SHA256SUMS)
tar -C "$tmp" -czf "dist/$base.tar.gz" "$base"
(cd dist && sha256sum "grundschule-2ab_${version}_all.deb" install.sh "$base.tar.gz" > SHA256SUMS)
