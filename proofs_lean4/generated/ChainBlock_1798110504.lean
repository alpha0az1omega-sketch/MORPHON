namespace Era3Chain
def TS : Nat := 1798110504
def BTC : Nat := 4817964
theorem valid : TS > 0 ∧ BTC > 0 := by decide
end Era3Chain
