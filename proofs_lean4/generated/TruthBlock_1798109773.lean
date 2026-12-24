namespace Era3
def BLOCK_TS : Nat := 1798109773
def BTC_CENTS : Nat := 4822251
def OWNER_PGP : Nat := 0x22FF89094
theorem block_truth : BLOCK_TS > 0 ∧ BTC_CENTS > 0 ∧ OWNER_PGP = 0x22FF89094 := by decide
end Era3
