import Lean

/-!
# A passage as a natural number

One article is stored as one natural number: its bytes, read in base 256, least
significant byte first. Checking that a quotation stands in it is then one
division and one comparison, done by the kernel.

The representation and the `law!` elaborator follow Leanvidhan
(https://github.com/Kuberwastaken/leanvidhan, Apache-2.0).

Core Lean only: no Mathlib, no axioms beyond the standard ones.
-/

namespace Kenya

open Lean Elab Term

structure Text where
  len : Nat
  code : Nat
  deriving DecidableEq, Repr

/-- Bytes to number, first byte least significant. Halving the range keeps long
passages quick to encode. -/
partial def encodeBytes (b : ByteArray) (lo hi : Nat) : Nat :=
  if hi ≤ lo then 0
  else if hi = lo + 1 then (b.get! lo).toNat
  else
    let mid := (lo + hi) / 2
    encodeBytes b lo mid + (encodeBytes b mid hi) <<< (8 * (mid - lo))

/-- `law!"..."` becomes the number its bytes spell, at elaboration time. -/
elab:max "law!" s:str : term => do
  let b := s.getString.toUTF8
  return mkApp2 (mkConst ``Text.mk) (mkNatLit b.size)
    (mkNatLit (encodeBytes b 0 b.size))

/-- Keep a-z, 0-9 and parentheses, lowercase A-Z, drop the rest. Parentheses
stay so that "(1) (a)" and "1a" remain different. -/
def foldByte (b : Nat) : Nat :=
  bif Nat.ble 97 b && Nat.ble b 122 then b
  else bif Nat.ble 65 b && Nat.ble b 90 then b + 32
  else bif Nat.ble 48 b && Nat.ble b 57 then b
  else bif Nat.beq b 40 || Nat.beq b 41 then b else 0

def foldGo : Nat → Nat → Nat → Nat → Nat → Text
  | 0, _, n, _, acc => ⟨n, acc⟩
  | k + 1, c, n, p, acc =>
    bif Nat.beq (foldByte (c % 256)) 0 then foldGo k (c / 256) n p acc
    else foldGo k (c / 256) (n + 1) (p * 256) (acc + p * foldByte (c % 256))

/-- The words of a text: letters, digits and parentheses, lowercased. -/
def Text.fold (t : Text) : Text := foldGo t.len t.code 0 1 0

/-- `q` stands in `t` at byte offset `i`, byte for byte. -/
def Text.has (t : Text) (i : Nat) (q : Text) : Bool :=
  Nat.ble (i + q.len) t.len && Nat.beq (t.code / 256 ^ i % 256 ^ q.len) q.code

end Kenya
