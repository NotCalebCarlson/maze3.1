{ pkgs ? import <nixpkgs> {} }:

let
    myPython = pkgs.python3.withPackages (ps: with ps; [
        pygame-original
        pytest

        (ps.buildPythonPackage rec {
            pname = "byu_pytest_utils";
            version = "0.8.4";
            pyproject = true;
            src = pkgs.fetchPypi {
                inherit pname version;
                hash = "sha256-nE1ZbEiQYGOanPvPFqX0tFlwfflyAo0M2pxwjJqJOSo=";
            };
            build-system = [ps.poetry-core];
            propagatedBuildInputs = [
                ps.pillow
                ps.beautifulsoup4
                ps.jinja2
                ps.pytest
            ];
            doCheck = false;
        })
        
    ]);
in
pkgs.mkShell {
    packages = [
        myPython
    ];
}