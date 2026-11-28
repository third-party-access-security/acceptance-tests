# Example run: an OpenSSH lab

This folder shows the suite applied once, end to end, to a small lab built
from open-source parts. It is an example of how to run cases and record
results. **It is not an assessment of OpenSSH.** One configuration was tested;
other configurations of the same software give other results, and several
failures below come from what this lab leaves out, not from the software.

Results: [records/RESULTS.md](records/RESULTS.md). Every observed value:
[records/results.json](records/results.json). Server logs are beside them.

## What was built

```
client ──▶ access boundary ──▶ target
           sshd, port 2201      sshd, port 2202
           account "gw"         shared account "maint"
           forwarding only      (stands in for a device with one login)

also on the host:  sshd, port 2203 (a target not in the grant, same authority)
                   sshd, port 2204 (another security domain, its own authority)
```

- The boundary and the targets on 2202 and 2203 trust one user certificate
  authority; the server on 2204 trusts a different one. A certificate is the
  grant: its key ID names the person, its principal says who they may act as,
  and its validity is the grant window.
- Two people (`alice`, `bob`) hold their own keys. `mallory` has a key but no
  grant. `team` has a grant for a shared team identity, which the servers do
  not accept.
- Password and keyboard-interactive sign-in are switched off on every server.
- Everything runs on one host, on the loopback interface.

## What it found

Ten core cases ran: three passed and seven failed. The failures are the useful
part, because each shows a gap the case is meant to find.

| Case | Result | In one line |
| --- | --- | --- |
| TPA-001.02 | PASS | Only the person with a valid individual grant got in. |
| TPA-008.02 | PASS | Two people on one shared account stayed distinguishable, down to each action. |
| TPA-003.02 | FAIL | Passwords were refused, but a key and certificate alone were enough: no second factor. |
| TPA-005.01 | FAIL | The window held for new connections, but nothing stopped a 52-week grant. |
| TPA-005.02 | FAIL | A session opened before expiry kept working after the grant ended. |
| TPA-007.04 | FAIL | Ending the session at the boundary did not end the command it had started on the target. |
| TPA-002.03 | FAIL | The target accepted a connection that skipped the boundary. |
| TPA-005.03 | FAIL | Keystrokes sent after the grant ended still reached the target. |
| TPA-002.02 | PASS | Through the boundary, other targets, another domain, another account and sudo were all refused. |
| TPA-006.05 | FAIL | From inside the approved session, other servers were reachable; only tunnelling was refused. |

Nine cases were not run because the lab has no approval workflow, supplier
roster, tamper-evident log store or log alerting, independent network data,
brokered credentials or AI agent. RESULTS.md gives the reason for each.

## What would change the failures

These are the gaps, not recommendations of a product.

- **TPA-003.02:** add a second factor at the access boundary, or issue
  certificates only after a phishing-resistant sign-in.
- **TPA-005.01:** issue grants through a tool that refuses a validity longer
  than G_max, instead of signing by hand.
- **TPA-005.02:** end sessions when their grant expires, by a process at the
  boundary that watches grant end times.
- **TPA-007.04:** run target sessions so that ending the session ends every
  process it started, for example by placing them in a group that is killed
  as a whole.
- **TPA-002.03:** make the target reachable only from the access boundary,
  for example with a separate network or a host firewall.
- **TPA-005.03:** the same fix as TPA-005.02, plus an idle-session timeout;
  then run the timeout half of the case and the safe-stop step.
- **TPA-006.05:** place the target in a segment from which only what the job
  needs is reachable. On one loopback interface this cannot be shown.

Each change needs its own run of the same case before anyone says it passes.

## Running it yourself

On a disposable Linux machine with OpenSSH and Python 3, as root:

```
python3 run_lab.py
```

It creates two local accounts (`gw`, `maint`), starts four sshd instances on
ports 2201 to 2204 bound to 127.0.0.1, runs the cases in about a minute and
writes `records/`. It does not clean up the accounts. Do not run it on a
machine you care about.

## Limits

- One host, one configuration, one run. Timings are from 1 to 2 second
  polling.
- The lab parameter values (G_max 8h, D_expiry 10s, D_stop 10s) are set for
  this lab only. The suite publishes no values; see BASIS.md.
- TPA-007.04 ran only the frozen-client variant, not the partitioned-node one.
- TPA-003.02 did not try replayed authentication material.
