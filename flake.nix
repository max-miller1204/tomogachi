{
  description = "Tomogachi terminal app (Python + Node)";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };

        python = pkgs.python312;
        pythonEnv = python.withPackages (ps: with ps; [ pytest ]);

        tomogachiPy = pkgs.writeShellApplication {
          name = "tomogachi";
          runtimeInputs = [ pythonEnv ];
          text = ''
            export PYTHONPATH="${toString ./.}:''${PYTHONPATH-}"
            exec python -m tomogachi_terminal.cli "$@"
          '';
        };

        tomogachiNode = pkgs.writeShellApplication {
          name = "tomogachi-node";
          runtimeInputs = [ pkgs.nodejs_24 ];
          text = ''
            exec node ${toString ./src/cli.js} "$@"
          '';
        };
      in
      {
        packages = {
          default = tomogachiPy;
          python-cli = tomogachiPy;
          node-cli = tomogachiNode;
        };

        apps = {
          default = {
            type = "app";
            program = "${tomogachiPy}/bin/tomogachi";
          };
          python = {
            type = "app";
            program = "${tomogachiPy}/bin/tomogachi";
          };
          node = {
            type = "app";
            program = "${tomogachiNode}/bin/tomogachi-node";
          };
        };

        devShells.default = pkgs.mkShell {
          packages = [
            pythonEnv
            pkgs.nodejs_24
            pkgs.sqlite
            pkgs.ruff
          ];
          shellHook = ''
            echo "Dev shell ready: python, pytest, node, sqlite available"
          '';
        };

        checks = {
          python-tests = pkgs.runCommand "python-tests" { buildInputs = [ pythonEnv ]; src = ./.; } ''
            cp -r "$src" source
            chmod -R +w source
            cd source
            export PYTHONPATH="$PWD"
            pytest -q tests/test_simulation.py tests/test_sprites.py
            touch $out
          '';

          node-tests = pkgs.runCommand "node-tests" { buildInputs = [ pkgs.nodejs_24 ]; src = ./.; } ''
            cp -r "$src" source
            chmod -R +w source
            cd source
            node --test tests/app.test.js tests/sprites.test.js
            touch $out
          '';
        };
      });
}
