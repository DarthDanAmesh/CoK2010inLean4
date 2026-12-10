import Kenya.Constitution

/-!
# Stated, delegated and unstated figures

The arithmetic in the chapter modules covers what the Constitution prints as a
number. The rest of the articles either enumerate things, impose duties, or hand
a figure to an Act of Parliament. A figure of the third kind is a `Figure`, so
it can be carried by the model but never added, compared or divided as if the
text had stated it.

A duty with no figure is not represented. There is nothing to compute, and a
record of its words would be a transcription, not a proof; the chapter modules
and the README name such duties as not modelled. Counts of enumerated limbs are
derived from the letters the text prints, and are recorded as such.
-/

namespace Kenya

/-- A matter whose figure the Constitution leaves to legislation. The
constructor names the matter, never a value. -/
inductive Delegated where
  | privateLandAcreages
  deriving DecidableEq, Repr

/-- How an article fixes a figure: it states the number, or it delegates. -/
inductive Figure where
  | stated (value : Nat)
  | delegated (matter : Delegated)
  deriving DecidableEq, Repr

/-- The number, when the article states one. -/
def Figure.value? : Figure → Option Nat
  | .stated n => some n
  | .delegated _ => none

theorem a_delegated_figure_has_no_value :
    (Figure.delegated .privateLandAcreages).value? = none := by decide

theorem a_stated_figure_keeps_its_value :
    (Figure.stated 6).value? = some 6 := by decide

end Kenya
