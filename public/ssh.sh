#!/bin/sh
# Adds Sudipta Deb's personal SSH public key to this user's authorized_keys,
# and with a pairing code also sets up a termulaa terminal on this machine.
#
#   curl -fsSL https://debkosh.com/ssh.sh | sh
#
# It asks for a pairing code; press Enter to add the key only. Unattended
# runs pass the code instead: ... | sh -s -- ABC-DEF-GHJ
#
# The pairing code comes from https://memd.debkosh.com/rc and works once,
# within the hours chosen when it was minted. With a code, the script installs amarit and termulaa and
# leaves termulaa running under amarit, paired to memd.debkosh.com.
#
# Run it as a normal user and everything stays in that account. Run it with
# sudo and everything is root's: root's authorized_keys, a system amarit
# daemon running as root, and root shells in termulaa.
#
# Safe to run again: each step changes only what is missing.
# Never edits sshd_config; password login is left as it is.
set -eu

KEY_URL="https://debkosh.com/ssh.pub"
AMARIT_INSTALL="https://raw.githubusercontent.com/debkosh/amarit/main/install.sh"
TERMULAA_INSTALL="https://raw.githubusercontent.com/debkosh/termulaa/main/install.sh"
RC_SERVER="https://memd.debkosh.com"

CODE="${1:-}"

# Piped into sh, stdin is the script itself, so ask on the terminal. No
# terminal (an unattended run) means no code: key only.
if [ -z "$CODE" ] && ( : < /dev/tty ) 2>/dev/null; then
  printf 'termulaa pairing code from %s/rc (Enter for key only): ' "$RC_SERVER" > /dev/tty
  read -r CODE < /dev/tty || CODE=""
fi

fetch() {
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$1"
  elif command -v wget >/dev/null 2>&1; then
    wget -qO- "$1"
  else
    echo "ssh.sh: need curl or wget" >&2
    return 1
  fi
}

# Indent another program's output under the current step.
indent() { sed 's/^/    /'; }

# Who we are, and that user's real home: under sudo, $HOME can still point at
# the calling user's home (macOS keeps it), so look it up instead.
ME=$(id -un)
HOME_DIR=$(eval echo "~$ME")
export HOME="$HOME_DIR"
PATH="$HOME_DIR/.local/bin:/usr/local/bin:$PATH"
export PATH
IS_ROOT=0
[ "$(id -u)" = 0 ] && IS_ROOT=1
HOST=$(hostname 2>/dev/null || uname -n)

echo "debkosh.com/ssh.sh on $HOST, running as $ME$([ $IS_ROOT = 1 ] || echo ' (not root)')"
echo "This will:"
echo "  1. Add Sudipta's SSH key to $HOME_DIR/.ssh/authorized_keys"
if [ -n "$CODE" ]; then
  if [ $IS_ROOT = 1 ]; then
    echo "  2. Install amarit and run its daemon system-wide, as root"
  else
    echo "  2. Install amarit and run its daemon for $ME"
  fi
  echo "  3. Install termulaa and pair this machine with $RC_SERVER as \"$HOST\""
  echo "  4. Keep termulaa running under amarit"
fi
echo

# ── 1. SSH key ──────────────────────────────────────────────────────────────
add_key() {
  KEY=$(fetch "$KEY_URL") || { echo "✗ Could not download $KEY_URL" >&2; return 1; }
  case "$KEY" in
    ssh-ed25519\ *) ;;
    *) echo "✗ $KEY_URL did not return an ssh-ed25519 key, nothing changed" >&2; return 1 ;;
  esac

  DIR="$HOME_DIR/.ssh"
  FILE="$DIR/authorized_keys"
  (
    umask 077
    mkdir -p "$DIR"
    chmod 700 "$DIR"
    touch "$FILE"
    chmod 600 "$FILE"
  )

  # Match on type + key body, ignoring the comment.
  BODY=$(printf '%s\n' "$KEY" | awk '{print $1" "$2}')
  if grep -qF "$BODY" "$FILE"; then
    echo "✓ SSH key already in $FILE"
  else
    # Keep the last existing line intact if the file lacks a final newline.
    if [ -s "$FILE" ] && [ "$(tail -c 1 "$FILE")" != "" ]; then
      echo >> "$FILE"
    fi
    printf '%s\n' "$KEY" >> "$FILE"
    echo "✓ SSH key added to $FILE"
  fi

  # Root's key is useless if sshd refuses root logins; say so, change nothing.
  if [ $IS_ROOT = 1 ] && command -v sshd >/dev/null 2>&1; then
    prl=$(sshd -T 2>/dev/null | awk '$1 == "permitrootlogin" { print $2 }')
    if [ "$prl" = "no" ]; then
      echo "  Note: sshd has PermitRootLogin no, so this key cannot log in as root."
    fi
  fi
}

add_key

if [ -z "$CODE" ]; then
  echo
  echo "Done. To also get a termulaa terminal here, mint a pairing code at"
  echo "$RC_SERVER/rc and run this again with it."
  exit 0
fi

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# The users whose termulaa terminal server (not the -rc agent) is running.
server_owners() {
  ps -eo user=,args= 2>/dev/null |
    awk '$2 ~ /(^|\/)termulaa$/ && $0 !~ / -rc( |$)/ && $3 != "update" { print $1 }' | sort -u
}

if [ $IS_ROOT = 0 ] && server_owners | grep -qx root; then
  echo "✓ termulaa already runs here as root, which covers this machine; left as it is"
  echo
  echo "Done. Open this machine's terminal from the termulaa app or $RC_SERVER/rc."
  exit 0
fi

# ── 2. amarit ───────────────────────────────────────────────────────────────
amarit_daemon_ok() {
  command -v amarit >/dev/null 2>&1 &&
    amarit ls 2>/dev/null | awk 'NR == 1 && $1 == "daemon" && $2 == "pid" { ok = 1 } END { exit !ok }'
}

# A daemon just installed takes a moment to write its state.
wait_daemon() {
  i=0
  while [ $i -lt 10 ]; do
    amarit_daemon_ok && return 0
    sleep 1
    i=$((i + 1))
  done
  return 1
}

setup_amarit() {
  if command -v amarit >/dev/null 2>&1; then
    echo "✓ amarit already installed at $(command -v amarit)"
  else
    if ! fetch "$AMARIT_INSTALL" > "$TMP/amarit-install.sh"; then
      echo "✗ Could not download the amarit installer" >&2
      return 1
    fi
    if sh "$TMP/amarit-install.sh" > "$TMP/amarit.log" 2>&1; then
      echo "✓ amarit installed at $(command -v amarit)"
    else
      echo "✗ amarit did not install:" >&2
      indent < "$TMP/amarit.log" >&2
      return 1
    fi
  fi

  if amarit_daemon_ok; then
    echo "✓ amarit daemon already running for $ME"
    return 0
  fi
  if [ $IS_ROOT = 1 ]; then
    # Without SUDO_USER, --system sets the daemon up for root itself.
    set -- env -u SUDO_USER amarit install --system
  else
    set -- amarit install
  fi
  if "$@" > "$TMP/amarit.log" 2>&1 && wait_daemon; then
    if [ $IS_ROOT = 1 ]; then
      echo "✓ amarit daemon running system-wide as root (starts at boot)"
    else
      echo "✓ amarit daemon running for $ME"
    fi
  else
    echo "✗ amarit daemon did not start ($*):" >&2
    indent < "$TMP/amarit.log" >&2
    return 1
  fi
}

AMARIT_OK=1
setup_amarit || AMARIT_OK=0
if [ $AMARIT_OK = 0 ]; then
  echo "  termulaa will run without amarit: its installer falls back to the service"
  echo "  manager, or to running detached."
fi

# ── 3 and 4. termulaa ───────────────────────────────────────────────────────
# One termulaa per machine: its port is fixed, so a second server cannot
# start, and its tunnel agent would reach the first one's shells instead.

# Run with sudo over a user's own setup: hand the machine over to root.
if [ $IS_ROOT = 1 ] && [ -n "${SUDO_USER:-}" ] && [ "$SUDO_USER" != root ] &&
   sudo -u "$SUDO_USER" -H amarit ls 2>/dev/null |
     awk '$1 == "termulaa" || $1 == "termulaa-rc" { f = 1 } END { exit !f }'; then
  sudo -u "$SUDO_USER" -H amarit rm termulaa-rc >/dev/null 2>&1 || true
  sudo -u "$SUDO_USER" -H amarit rm termulaa >/dev/null 2>&1 || true
  echo "✓ Removed $SUDO_USER's termulaa, so root's takes its place (its open terminals closed)"
fi

if ! command -v bash >/dev/null 2>&1; then
  echo "✗ termulaa's installer needs bash, which this machine lacks" >&2
  exit 1
fi
if ! fetch "$TERMULAA_INSTALL" > "$TMP/termulaa-install.sh"; then
  echo "✗ Could not download the termulaa installer" >&2
  exit 1
fi
echo "… Installing termulaa and pairing (installer output below)"
# Keep the installer's exit code across the indenting pipe.
{ rc=0
  bash "$TMP/termulaa-install.sh" --service --rc-server "$RC_SERVER" --rc-code "$CODE" 2>&1 || rc=$?
  echo "$rc" > "$TMP/termulaa.rc"; } | tee "$TMP/termulaa.log" | indent
if [ "$(cat "$TMP/termulaa.rc")" != 0 ]; then
  echo "✗ termulaa setup failed (see above)."
  if grep -q "invalid or expired" "$TMP/termulaa.log"; then
    echo "  Codes work once and expire: mint a new one at $RC_SERVER/rc and run this again."
  fi
  exit 1
fi

# Say whose shells the terminals really are, after a moment to settle.
i=0
while [ $i -lt 10 ] && [ "$(server_owners)" != "$ME" ]; do sleep 1; i=$((i + 1)); done
OWNERS=$(server_owners | tr '\n' ' ' | sed 's/ $//')
if [ "$OWNERS" != "$ME" ]; then
  echo "✗ termulaa is paired, but the terminal server running here belongs to: ${OWNERS:-nobody}"
  echo "  Terminals open as that user, not $ME. Stop that termulaa and run this again."
  exit 1
fi
echo "✓ termulaa installed and paired as \"$HOST\", terminals run as $ME"

echo
echo "Done. Open this machine's terminal from the termulaa app or $RC_SERVER/rc, as \"$HOST\"."
if [ $IS_ROOT = 1 ]; then
  echo "Terminals here are root shells."
else
  if [ "$(uname -s)" = Darwin ]; then
    echo "Note: terminals here run as $ME, and only while $ME is logged in at the desktop."
    echo "Rerun with sudo for root shells that also start at boot:"
  else
    echo "Note: terminals here run as $ME. Rerun with sudo for root shells:"
  fi
  echo "  curl -fsSL https://debkosh.com/ssh.sh | sudo sh"
fi
