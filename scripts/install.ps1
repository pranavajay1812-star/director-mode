# Install Director Mode skills into ~/.claude/skills (or -Dest), then offer to connect the Kenerate MCP.
# Runs only local copies from this repository. Nothing is downloaded.
param([string]$Dest = (Join-Path $HOME ".claude\skills"))
$Here = Split-Path -Parent $PSScriptRoot
New-Item -ItemType Directory -Force -Path $Dest | Out-Null
Get-ChildItem -Directory (Join-Path $Here "skills") | ForEach-Object {
  $target = Join-Path $Dest $_.Name
  if (Test-Path $target) { Write-Host "skip   $($_.Name) (already installed; remove it first to update)" }
  else { Copy-Item -Recurse $_.FullName $target; Write-Host "added  $($_.Name)" }
}
Write-Host ""
Write-Host "Skills installed in $Dest"
if (Get-Command claude -ErrorAction SilentlyContinue) {
  $ok = Read-Host "Connect the Kenerate MCP to Claude Code now (browser sign-in)? [Y/n]"
  if ($ok -eq "" -or $ok -match "^[yY]") {
    claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp
    Write-Host "Now open Claude Code, type /mcp, pick 'kenerate' and choose Authenticate."
  }
} else {
  Write-Host "Next: connect Kenerate. In Claude Code run:"
  Write-Host "  claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp"
  Write-Host "Other clients: https://kenerateai.com/app/mcp  (or ask Claude: 'connect Kenerate')"
}
