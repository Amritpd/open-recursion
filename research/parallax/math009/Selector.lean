import Init

namespace FourSigns
def vertices := List.range 16
def bits := [1, 2, 4, 8]
def char (s x : Nat) : Int :=
  if (bits.filter fun b => (s &&& x &&& b) != 0).length % 2 == 0 then 1 else -1
def size (s : Nat) : Int := (bits.filter fun b => s &&& b != 0).length
def f (x : Nat) : Int := if (x &&& 4) == 0 then char 8 x else char 3 x
def mass (x : Nat) : Int :=
  4 - ((bits.filter fun b => f x != f (x ^^^ b)).length : Int)
def coeff (s : Nat) := (vertices.map fun x => f x * char s x).sum
def beta (s : Nat) := (vertices.map fun x => mass x * f x * char s x).sum

set_option maxRecDepth 8000
set_option maxHeartbeats 5000000

-- Counts use all 16 vertices, so a flip count of 8 means influence 1/2.
theorem edges :
    (vertices.all fun x => (f x)^2 == 1) = true ∧ coeff 0 = 0 ∧
    (bits.map fun b => (vertices.filter fun x => f x != f (x ^^^ b)).length)
      = [8, 8, 8, 8] := by
  decide +kernel

-- The contact law has denominator 32 and uniform coordinate prices.
theorem moments :
    (vertices.map mass).sum = 32 ∧
    (vertices.all fun x => decide (0 < mass x)) = true ∧
    (vertices.all fun s => beta s == (4 - size s)*coeff s) = true := by
  decide +kernel

-- Masks containing the last bit. Divide by 32 before squaring.
theorem obstruction :
    ((vertices.filter fun s => s &&& 8 != 0).map beta) = [24,0,0,0,16,0,0,0] ∧
    (8 : Int) * (2 * beta 8 ^ 2 + beta 12 ^ 2) = 11 * 32^2 := by
  decide +kernel
end FourSigns
#print axioms FourSigns.edges
#print axioms FourSigns.moments
#print axioms FourSigns.obstruction
