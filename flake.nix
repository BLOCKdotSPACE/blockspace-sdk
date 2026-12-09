{
  description = "Blockspace platform SDKs (Python, TypeScript), generated from the curated /v1 contract";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
      forAll = f: nixpkgs.lib.genAttrs systems (s: f nixpkgs.legacyPackages.${s});
    in
    {
      # Everything `just` needs. The generators themselves are pinned by
      # tools/generator-requirements.txt (hashes) and typescript/package-lock.json.
      devShells = forAll (pkgs: {
        default = pkgs.mkShell {
          packages = [ pkgs.python313 pkgs.uv pkgs.nodejs_22 pkgs.just pkgs.git ];
          env.UV_PYTHON_DOWNLOADS = "never";
        };
      });
    };
}
