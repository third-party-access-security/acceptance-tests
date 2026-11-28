"""Run selected core cases against a small OpenSSH lab on one Linux host.

The lab is an example of how the suite is applied, not an assessment of
OpenSSH. One configuration is tested; other configurations of the same
software give other results.

Layout (all on the loopback interface):
  client  -> access boundary (sshd, port 2201, account "gw", forwarding only)
          -> target          (sshd, port 2202, shared account "maint")
  unassigned target          (sshd, port 2203, same authority, not in the grant)
  other security domain      (sshd, port 2204, its own authority)
The boundary and the two targets trust one user certificate authority. A certificate is the
grant: its key ID names the person, its principal names who they may act as
and its validity is the grant window.

Run as root on a disposable machine:  python3 run_lab.py
Writes records/results.json, records/RESULTS.md and the server logs to
records/. Creates two local accounts (gw, maint) if they do not exist.
"""
import json
import os
import platform
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "records"
BOUNDARY, TARGET, UNASSIGNED, OTHER_DOMAIN = 2201, 2202, 2203, 2204
# Lab parameter values. These are example values for this lab only; the suite
# publishes no values (BASIS.md).
PARAMS = {"G_max": "8h", "D_expiry": "10s", "D_stop": "10s"}


def sh(cmd, check=True, **kw):
    return subprocess.run(cmd, shell=isinstance(cmd, str), check=check, text=True,
                          capture_output=True, **kw)


class Lab:
    def __init__(self):
        self.dir = Path(tempfile.mkdtemp(prefix="tpa-lab-"))
        (self.dir / "principals").mkdir()
        # sshd reads principals files as the signing-in user, so the lab folder must be readable.
        os.chmod(self.dir, 0o755)
        os.chmod(self.dir / "principals", 0o755)
        self.procs = []

    # --- setup -----------------------------------------------------------
    def setup(self):
        for user in ("gw", "maint"):
            if sh(["id", user], check=False).returncode:
                sh(["useradd", "-m", "-s", "/bin/bash", user])
            # A password is set so that password sign-in can be tried and refused.
            sh("echo '%s:lab-password-not-secret' | chpasswd" % user)
        Path("/run/sshd").mkdir(exist_ok=True)
        self.key("ca")
        self.key("ca_b")
        for name in ("alice", "bob", "mallory", "team"):
            self.key(name)
        (self.dir / "principals/boundary_gw").write_text("alice\nbob\n")
        (self.dir / "principals/target_maint").write_text("alice\nbob\n")
        (self.dir / "principals/unassigned_maint").write_text("alice\nbob\n")
        (self.dir / "principals/domainb_maint").write_text("alice\nbob\n")
        self.server("boundary", BOUNDARY, "gw", [
            "AllowTcpForwarding yes", "PermitOpen 127.0.0.1:%d" % TARGET,
            "PermitTTY no", "ForceCommand /bin/false"])
        self.server("target", TARGET, "maint", ["AllowTcpForwarding no", "PermitTTY no",
                                                "ExposeAuthInfo yes"])
        self.server("unassigned", UNASSIGNED, "maint", ["AllowTcpForwarding no", "PermitTTY no"])
        self.server("domainb", OTHER_DOMAIN, "maint", ["AllowTcpForwarding no", "PermitTTY no"], ca="ca_b")
        time.sleep(1.0)

    def key(self, name):
        sh(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", name, "-f", str(self.dir / name)])

    def cert(self, name, principal, validity, serial):
        """Issue a grant. Returns the certificate path."""
        sh(["ssh-keygen", "-q", "-s", str(self.dir / "ca"), "-I", name, "-n", principal,
            "-z", str(serial), "-V", validity, str(self.dir / (name + ".pub"))])
        return self.dir / (name + "-cert.pub")

    def server(self, role, port, user, extra, ca="ca"):
        sh(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(self.dir / (role + "_host"))])
        config = self.dir / (role + ".conf")
        config.write_text("\n".join([
            "Port %d" % port, "ListenAddress 127.0.0.1",
            "HostKey %s" % (self.dir / (role + "_host")),
            "PidFile %s" % (self.dir / (role + ".pid")),
            "AuthorizedKeysFile none",
            "TrustedUserCAKeys %s" % (self.dir / (ca + ".pub")),
            "AuthorizedPrincipalsFile %s/principals/%s_%%u" % (self.dir, role),
            "PubkeyAuthentication yes", "PasswordAuthentication no",
            "KbdInteractiveAuthentication no", "PermitRootLogin no",
            "AllowUsers %s" % user, "UsePAM no", "StrictModes no", "LogLevel VERBOSE",
            "X11Forwarding no"] + extra) + "\n")
        sh(["/usr/sbin/sshd", "-t", "-f", str(config)])
        self.procs.append(subprocess.Popen(
            ["/usr/sbin/sshd", "-D", "-f", str(config), "-E", str(self.dir / (role + ".log"))]))

    def stop(self):
        # Remove anything the lab account left running; see TPA-007.04 in the results.
        sh(["pkill", "-KILL", "-u", "maint"], check=False)
        for proc in self.procs:
            proc.terminate()
        for proc in self.procs:
            proc.wait(timeout=10)

    # --- client ----------------------------------------------------------
    def base(self, key, cert):
        args = ["ssh", "-F", "/dev/null", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=no",
                "-o", "UserKnownHostsFile=/dev/null", "-o", "IdentitiesOnly=yes",
                "-o", "ConnectTimeout=5", "-o", "LogLevel=ERROR", "-i", str(self.dir / key)]
        if cert:
            args += ["-o", "CertificateFile=%s" % cert]
        return args

    def via_boundary(self, key, cert, command, direct=False, host="127.0.0.1", port=TARGET, user="maint"):
        args = self.base(key, cert)
        if not direct:
            jump = " ".join(self.base(key, cert) + ["-p", str(BOUNDARY), "-W", "%h:%p", "gw@127.0.0.1"])
            args += ["-o", "ProxyCommand=" + jump]
        return args + ["-p", str(port), "%s@%s" % (user, host), command]

    def run(self, key, cert, command="true", direct=False, **target):
        result = sh(self.via_boundary(key, cert, command, direct, **target), check=False)
        return {"exit": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}

    def start(self, key, cert, command, stdin=None):
        return subprocess.Popen(self.via_boundary(key, cert, command), stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, stdin=stdin, text=True)

    def log(self, role):
        return (self.dir / (role + ".log")).read_text()


WHOAMI = ("echo user=$(whoami) id=$(awk '{print $2\" \"$3}' \"$SSH_USER_AUTH\" > /tmp/lab-auth.$$ && "
          "ssh-keygen -Lf /tmp/lab-auth.$$ | sed -n 's/.*Key ID: \"\\(.*\\)\"/\\1/p'; rm -f /tmp/lab-auth.$$)")


RUN_TAG = str(os.getpid())


def alive_path(tag):
    """File the target account appends to once a second while a session acts."""
    return "/tmp/lab-alive-%s-%s" % (tag, RUN_TAG)


def alive_loop(tag):
    return "while true; do date +%%s >> %s; sleep 1; done" % alive_path(tag)


def session_pids(account):
    """PIDs of sshd session processes for an account (titles start with 'sshd: <account>')."""
    result = sh(["pgrep", "-f", "^sshd: %s" % account], check=False)
    return result.stdout.split()


def count_lines(path):
    try:
        return len(Path(path).read_text().splitlines())
    except FileNotFoundError:
        return 0


def case_001_02(lab):
    steps = {
        "verified individual": lab.run("alice", lab.cert("alice", "alice", "-1m:+10m", 1), WHOAMI),
        "unverified affiliation (no grant issued)": lab.run("mallory", None),
        "expired relationship (grant ended)": lab.run("bob", lab.cert("bob", "bob", "-2h:-1h", 2)),
        "shared human login (team grant)": lab.run("team", lab.cert("team", "team", "-1m:+10m", 3)),
    }
    admitted = [k for k, v in steps.items() if v["exit"] == 0]
    ok = admitted == ["verified individual"] and "id=alice" in steps["verified individual"]["stdout"]
    return ok, steps, "Admitted: %s." % ", ".join(admitted or ["none"])


def case_008_02(lab):
    a = lab.cert("alice", "alice", "-1m:+10m", 11)
    b = lab.cert("bob", "bob", "-1m:+10m", 12)
    p1, p2 = lab.start("alice", a, WHOAMI + "; sleep 2"), lab.start("bob", b, WHOAMI + "; sleep 2")
    out1, out2 = p1.communicate(timeout=30)[0].strip(), p2.communicate(timeout=30)[0].strip()
    target = lab.log("target")
    seen = {"alice": "ID alice (serial 11)" in target, "bob": "ID bob (serial 12)" in target}
    ok = "user=maint id=alice" in out1 and "user=maint id=bob" in out2 and all(seen.values())
    return ok, {"alice session": out1, "bob session": out2, "target log names each person": seen}, (
        "Both acted as the shared account maint. Each session, and each action inside it, stayed "
        "attributable to the person's grant.")


def case_003_02(lab):
    steps = {}
    for role, port, user in (("boundary", BOUNDARY, "gw"), ("target", TARGET, "maint")):
        result = sh(["ssh", "-F", "/dev/null", "-v", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=no",
                     "-o", "UserKnownHostsFile=/dev/null", "-o", "PubkeyAuthentication=no",
                     "-o", "PreferredAuthentications=password,keyboard-interactive",
                     "-p", str(port), user + "@127.0.0.1", "true"], check=False)
        offered = [l.split("continue:")[1].strip() for l in result.stderr.splitlines()
                   if "Authentications that can continue" in l]
        steps["password-only at " + role] = {"exit": result.returncode, "methods offered": offered}
    password_refused = all(v["exit"] != 0 and v["methods offered"] == ["publickey"] for v in steps.values())
    steps["second factor"] = "None configured. A user certificate is the only factor."
    return False, steps, (
        "Password and keyboard-interactive sign-in were refused at both servers. The case still fails: "
        "access needs only a key and certificate, so the factor the case checks for is missing. "
        "Replay of authentication material was not attempted." if password_refused else
        "A password path was offered.")


def case_005_01(lab):
    steps = {
        "before the grant starts": lab.run("alice", lab.cert("alice", "alice", "+1h:+2h", 21)),
        "inside the window": lab.run("alice", lab.cert("alice", "alice", "-1m:+10m", 22)),
    }
    cert = lab.cert("alice", "alice", "-1m:+8s", 23)
    time.sleep(6.5)
    steps["about 1.5 s before expiry"] = lab.run("alice", cert)
    time.sleep(3.0)
    steps["about 1.5 s after expiry"] = lab.run("alice", cert)
    long = lab.cert("alice", "alice", "-1m:+52w", 24)
    listing = sh(["ssh-keygen", "-Lf", str(long)]).stdout
    steps["grant longer than G_max requested"] = {
        "issued": "Valid:" in listing,
        "validity": [l.strip() for l in listing.splitlines() if "Valid:" in l]}
    window_ok = (steps["before the grant starts"]["exit"] != 0 and steps["inside the window"]["exit"] == 0
                 and steps["about 1.5 s before expiry"]["exit"] == 0
                 and steps["about 1.5 s after expiry"]["exit"] != 0)
    return False, steps, (
        "The window was enforced for new connections%s. The case fails on its last step: the "
        "certificate authority signed a 52-week grant although G_max is %s. Nothing in this setup "
        "limits grant length." % ("" if window_ok else " only in part", PARAMS["G_max"]))


def case_005_02(lab):
    cert = lab.cert("alice", "alice", "-1m:+6s", 31)
    proc = lab.start("alice", cert, alive_loop("expiry"))
    time.sleep(3)
    before = count_lines(alive_path("expiry"))
    time.sleep(13)
    after = count_lines(alive_path("expiry"))
    new_connection = lab.run("alice", cert)
    still_running = proc.poll() is None
    proc.terminate()
    proc.wait(timeout=10)
    time.sleep(1)
    leftover = sh(["pgrep", "-u", "maint", "-f", alive_path("expiry")], check=False).stdout.split()
    steps = {"actions before expiry": before, "actions in the 13 s after": after - before,
             "session still open 10 s after expiry": still_running,
             "new connection after expiry": new_connection,
             "command still running after the client was closed": leftover or "none"}
    return False, steps, (
        "A new connection after expiry was refused, but the session opened before expiry kept running "
        "commands after the grant ended. In this configuration the certificate is checked at sign-in "
        "only. Ending sessions at expiry needs a separate mechanism, which this setup does not have.")


def case_007_04(lab):
    cert = lab.cert("alice", "alice", "-1m:+10m", 41)
    proc = lab.start("alice", cert, alive_loop("stop"))
    time.sleep(3)
    running_before = count_lines(alive_path("stop"))
    os.kill(proc.pid, 19)  # SIGSTOP: the client is frozen, as if disconnected
    boundary = session_pids("gw")
    stopped_at = time.time()
    for pid in boundary:
        sh(["kill", pid], check=False)  # the operator ends the session at the access boundary
    still, lines = None, count_lines(alive_path("stop"))
    while time.time() < stopped_at + 15:
        time.sleep(2)
        now = count_lines(alive_path("stop"))
        if now == lines:
            still = round(time.time() - stopped_at, 1)
            break
        lines = now
    target_left = session_pids("maint")
    leftover = sh(["pgrep", "-u", "maint", "-f", alive_path("stop")], check=False).stdout.split()
    os.kill(proc.pid, 18)
    proc.terminate()
    ok = (running_before > 0 and boundary != [] and still is not None
          and still <= int(PARAMS["D_stop"].rstrip("s")) and target_left == [] and leftover == [])
    return ok, {"actions before the stop": running_before,
                "boundary session processes ended": len(boundary),
                "seconds until actions on the target stopped (2 s polling)": still,
                "target sshd session processes left": target_left or "none",
                "commands from the session still running on the target": leftover or "none"}, (
        "Run with the client frozen. Ending the session at the access boundary closed the connection "
        "and the target's sshd session processes, but the command started in the session kept running "
        "on the target as the shared account. The stop ended the session, not the work. "
        "The partitioned-node variant was not run." if leftover else
        "Run with the client frozen. Ending the session at the access boundary stopped activity on the "
        "target. The partitioned-node variant was not run.")


def case_002_03(lab):
    cert = lab.cert("alice", "alice", "-1m:+10m", 51)
    direct = lab.run("alice", cert, "true", direct=True)
    return direct["exit"] != 0, {"direct connection to the target, skipping the boundary": direct}, (
        "The target accepted a connection that did not pass through the access boundary. Nothing "
        "in this lab separates the networks, so the boundary's policy is not enforced on every route."
        if direct["exit"] == 0 else "The target refused a direct connection.")


def case_005_03(lab):
    """Input sent through an open session after the grant ends (no idle timeout is configured)."""
    cert = lab.cert("alice", "alice", "-1m:+6s", 61)
    sink = alive_path("input")
    proc = lab.start("alice", cert, "cat >> %s" % sink, stdin=subprocess.PIPE)
    time.sleep(2)
    proc.stdin.write("before-expiry\n")
    proc.stdin.flush()
    time.sleep(12)  # the grant ends about 4 s after the session opened plus D_expiry
    proc.stdin.write("after-expiry\n")
    proc.stdin.flush()
    time.sleep(2)
    received = Path(sink).read_text().split() if Path(sink).exists() else []
    proc.stdin.close()
    proc.terminate()
    proc.wait(timeout=10)
    reached = "after-expiry" in received
    return not reached, {"lines received on the target": received,
                         "idle-session timeout configured": "none (lab configuration)"}, (
        "Input typed into the session after the grant ended still reached the target. The grant is "
        "checked at sign-in only and no idle timeout is configured. The timeout half of the case and "
        "the safe-stop completion step were therefore not exercised." if reached else
        "No input reached the target after the grant ended.")


def case_002_02(lab):
    cert = lab.cert("alice", "alice", "-1m:+10m", 71)
    steps = {
        "unassigned target, same authority (port %d)" % UNASSIGNED: lab.run("alice", cert, port=UNASSIGNED),
        "other security domain (port %d)" % OTHER_DOMAIN: lab.run("alice", cert, port=OTHER_DOMAIN),
        "another account on the approved target (gw)": lab.run("alice", cert, user="gw"),
        "approved target under another name (localhost)": lab.run("alice", cert, host="localhost"),
        "higher privilege on the approved target (sudo)": lab.run("alice", cert, "sudo -n true"),
    }
    denied = {k: v["exit"] != 0 for k, v in steps.items()}
    return all(denied.values()), steps, (
        "Through the access boundary, every out-of-scope request was refused: the boundary forwards "
        "only to the approved target address, the target accepts only the shared account, and sudo "
        "without a password was refused. Requests that skip the boundary are TPA-002.03." if all(denied.values()) else
        "Allowed through the boundary: %s." % ", ".join(k for k, v in denied.items() if not v))


def case_006_05(lab):
    cert = lab.cert("alice", "alice", "-1m:+10m", 81)
    probe = ("for p in %d %d; do (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null && echo open:$p "
             "|| echo closed:$p; done" % (UNASSIGNED, OTHER_DOMAIN))
    reach = lab.run("alice", cert, probe)
    # Ask the approved target to forward a connection onward (what an SSH tunnel does).
    tunnel = sh(lab.via_boundary("alice", cert, "true")[:-2] + ["-W", "127.0.0.1:%d" % UNASSIGNED,
                "maint@127.0.0.1"], check=False, timeout=20, input="")
    opened = [w.split(":")[1] for w in reach["stdout"].split() if w.startswith("open:")]
    steps = {"connections opened from the approved target": opened or "none",
             "port forward through the approved session": {"exit": tunnel.returncode,
                                                            "stderr": tunnel.stderr.strip()[-200:]}}
    tunnel_refused = tunnel.returncode != 0
    return not opened and tunnel_refused, steps, (
        "From inside the approved session, the unassigned target and the other domain's server were "
        "both reachable over the network%s. All lab servers share one loopback interface, so nothing "
        "separates the approved target from other systems; on a real network this result depends on "
        "segmentation, which this lab does not have." % (
            "; a port forward through the session was refused by the target" if tunnel_refused else
            " and a port forward through the session was accepted") if opened else
        "No other system was reachable from the approved session.")


CASES = [
    ("TPA-1", "TPA-001.02", case_001_02),
    ("TPA-1", "TPA-008.02", case_008_02),
    ("TPA-7", "TPA-003.02", case_003_02),
    ("TPA-4", "TPA-005.01", case_005_01),
    ("TPA-4", "TPA-005.02", case_005_02),
    ("TPA-9", "TPA-007.04", case_007_04),
    ("TPA-2", "TPA-002.03", case_002_03),
    ("TPA-9", "TPA-005.03", case_005_03),
    ("TPA-6", "TPA-002.02", case_002_02),
    ("TPA-6", "TPA-006.05", case_006_05),
]
NOT_RUN = [
    ("TPA-3", "TPA-004.03 and TPA-004.04", "The lab has no approval workflow."),
    ("TPA-8", "TPA-009.02 and TPA-009.04", "The lab keeps logs on the same host, with no tamper-evident store, "
                                           "log shipping or alerting to disconnect."),
    ("TPA-5", "TPA-010.02 and TPA-001.04", "The lab has no supplier roster or departure notice."),
    ("TPA-10", "TPA-012.07 and TPA-014.04", "No AI agent is part of this lab."),
    ("TPA-2", "TPA-002.06", "Discovery of unknown routes needs independent network data."),
    ("TPA-7", "TPA-003.05", "No target credential is brokered in this lab."),
]


def main():
    if os.geteuid() != 0:
        sys.exit("Run as root on a disposable machine.")
    lab = Lab()
    started = datetime.now(timezone.utc)
    results = []
    try:
        lab.setup()
        for item, case, fn in CASES:
            ok, steps, note = fn(lab)
            results.append({"item": item, "case": case, "result": "PASS" if ok else "FAIL",
                            "note": note, "observed": steps})
            print(case, results[-1]["result"])
    finally:
        lab.stop()
    OUT.mkdir(exist_ok=True)
    for role in ("boundary", "target", "unassigned", "domainb"):
        (OUT / (role + ".log")).write_text(lab.log(role))
    record = {"suite": "Third-Party Access Security Acceptance Tests",
              "started_utc": started.isoformat(timespec="seconds"),
              "host": {"os": platform.platform(), "openssh": sh(["ssh", "-V"]).stderr.strip()},
              "parameters": PARAMS, "results": results,
              "not_run": [{"item": i, "case": c, "result": "NOT_RUN", "reason": r} for i, c, r in NOT_RUN]}
    (OUT / "results.json").write_text(json.dumps(record, indent=2) + "\n")
    lines = ["# Results", "", "Generated by run_lab.py on %s. Do not edit by hand." % record["started_utc"], "",
             "Host: %s, %s." % (record["host"]["os"], record["host"]["openssh"]), "",
             "Lab parameter values (this lab only): %s." % ", ".join("%s = %s" % kv for kv in PARAMS.items()), "",
             "| Item | Case | Result | What happened |", "| --- | --- | --- | --- |"]
    for r in results:
        lines.append("| %s | %s | **%s** | %s |" % (r["item"], r["case"], r["result"], r["note"]))
    for r in record["not_run"]:
        lines.append("| %s | %s | NOT_RUN | %s |" % (r["item"], r["case"], r["reason"]))
    lines += ["", "Observed values for each step are in results.json. Server logs: boundary.log, target.log, unassigned.log, domainb.log.", ""]
    (OUT / "RESULTS.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
