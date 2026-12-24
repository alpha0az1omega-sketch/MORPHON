namespace Era3Chain
def TS : Nat := 1798109858
def BTC : Nat := 4821859
theorem valid : TS > 0 ∧ BTC > 0 := by decide
end Era3Chain
