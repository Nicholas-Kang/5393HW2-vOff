class MolecularBiquadFilter:

    def __init__(self):
        # init bufffers
        self.D1 = 0.0  # output first delay
        self.D2 = 0.0  # output 2nd delay
        self.Y = 0.0   # output
        
    def process_cycle(self, X: float, cycle_num: int) -> float:
    
        # 1/8 feedback
        W = X + (self.D1 / 8.0) + (self.D2 / 8.0)
        
        # calculate sum
        self.Y = (W / 8.0) + (self.D1 / 8.0) + (self.D2 / 8.0)
        
        #state updates
        self.D2 = self.D1
        self.D1 = W
        
        print(f"Cycle {cycle_num}: Input X = {X:3} | Output Y = {self.Y:8.4f} | "
              f"New D1 = {self.D1:8.4f} | New D2 = {self.D2:8.4f}")
        
        # sampling
        sampled_Y = self.Y
        self.Y = 0.0 
        
        return sampled_Y

def run_biquad_simulation():
    # intput seq
    inputs = [100, 5, 500, 20, 250]
    
    print("Starting Biquad Filter Simulation for 5 Cycles...")
    print("-" * 75)
    
    biquad = MolecularBiquadFilter()
    
    for i, x_val in enumerate(inputs, 1):
        biquad.process_cycle(X=x_val, cycle_num=i)
        
    print("-" * 75)

if __name__ == "__main__":
    run_biquad_simulation()