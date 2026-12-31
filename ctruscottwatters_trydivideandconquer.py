from collections import deque
""" Charles Thomas Wallace Truscott
(Computational Thinking with Python MITx, Using Python for Research Harvard T.H. Chan School of Medicine)

I love you Dad Mark William Watters

New Year's Day, 1st of January 2027

Studying a Diploma of Computer Science with SAE College in 2027, very excited :)
Reduced from exponential time to theta V + E

"""

class RubiksState(object):
    def __init__(self, tlf, blf, trf, brf, tlb, blb, trb, brb):
        self.tlf = tlf
        self.blf = blf
        self.trf = trf
        self.brf = brf
        self.tlb = tlb
        self.blb = blb
        self.trb = trb
        self.brb = brb
        
        self.left_face = [self.tlb[1], self.tlf[1], self.blb[1], self.blf[1]]
        self.right_face = [self.trf[1], self.trb[1], self.brf[1], self.brb[1]]
        self.front_face = [self.tlf[2], self.trf[2], self.blf[2], self.brf[2]]
        self.back_face = [self.trb[2], self.tlb[2], self.brb[2], self.blb[2]]
        self.up_face  = [self.tlb[0], self.trb[0], self.tlf[0], self.trf[0]]
        self.down_face = [self.blf[0], self.brf[0], self.blb[0], self.brb[0]]
        self.orientation = [self.front_face, self.left_face, self.right_face, self.back_face, self.up_face, self.down_face]
#        print("Front face: {}".format(self.front_face))
#        print("Left Face: {}".format(self.left_face))
#        print("Right Face: {}".format(self.right_face))
#        print("Back Face: {}".format(self.back_face))
#        print("Up face: {}".format(self.up_face))
#        print("Down face:{}".format(self.down_face))
#        self.moves = moves

    def L(self):
        """ Correcting move: clockwise rotation

		TLB -> TLF
		TLF -> BLF
		BLF -> BLB
		BLB -> TLB

		(L)  """
        ntlf, nblf, ntlb, nblb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlf, tblf, ttlb, tblb = self.tlf, self.blf, self.tlb, self.blb
        ntlf[0], ntlf[1], ntlf[2] = ttlb[2], ttlb[1], ttlb[0]
        nblf[0], nblf[1], nblf[2] = ttlf[2], ttlf[1], ttlf[0]
        ntlb[0], ntlb[1], ntlb[2] = tblb[2], tblb[1], tblb[0]
        nblb[0], nblb[1], nblb[2] = tblf[2], tblf[1], tblf[0]
        
        n = RubiksState(ntlf, nblf, self.trf.copy(), self.brf.copy(), ntlb, nblb, self.trb.copy(), self.brb.copy())
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def L2(self):
        """ Correcting move: clockwise rotation

		TLF -> BLB
		BLB -> TLF
		BLF -> TLB
		TLB -> BLF

		(L2)
			 """
        nblb, ntlf, ntlb, nblf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlf, tblb, tblf, ttlb = self.tlf, self.blb, self.blf, self.tlb
        nblb[0], nblb[1], nblb[2] = ttlf[0], ttlf[1], ttlf[2]
        ntlf[0], ntlf[1], ntlf[2] = ttlb[0], ttlb[1], ttlb[2]
        ntlb[0], ntlb[1], ntlb[2] = tblf[0], tblf[1], tblf[2]
        nblf[0], nblf[1], nblf[2] = ttlb[0], ttlb[1], ttlb[2]
        
        n = RubiksState(ntlf, nblf, self.trf.copy(), self.brf.copy(), ntlb, nblb, self.trb.copy(), self.brb.copy())
        return n
    def Linv(self):
    	""" Correcting move: counter-clockwise rotation

		TLF -> TLB
		TLB -> BLB
		BLB -> BLF
		BLF -> TLF

		(L inverse)
		 """
    	ntlf, nblf, ntlb, nblb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
    	ttlf, tblf, ttlb, tblb = self.tlf, self.blf, self.tlb, self.blb
    	ntlb[2], ntlb[1], ntlb[0] = ttlf[0], ttlf[1], ttlf[2]
    	nblb[2], nblb[1], nblb[0] = ttlb[0], ttlb[1], ttlb[2]
    	nblf[2], nblf[1], nblf[0] = tblb[0], tblb[1], tblb[2]
    	ntlf[2], ntlf[1], ntlf[0] = tblf[0], tblf[1], tblf[2]
    	
    	n = RubiksState(ntlf, nblf, self.trf.copy(), self.brf.copy(), ntlb, nblb, self.trb.copy(), self.brb.copy())
    	return n
    def R(self):
        """ Correcting move: clockwise rotation

		Seems to already be in proper form standardised by Rubik's cube guides

		TRF -> TRB
		TRB -> BRB
		BRB -> BRF
		BRF -> TRF

		(R) """
        ttrf, tbrf, ttrb, tbrb = self.trf, self.brf, self.trb, self.brb
        ntrf, nbrf, ntrb, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ntrb[2], ntrb[1], ntrb[0] = ttrf[0], ttrf[1], ttrf[2]
        nbrb[2], nbrb[1], nbrb[0] = ttrb[0], ttrb[1], ttrb[2]
        nbrf[2], nbrf[1], nbrf[0] = tbrb[0], tbrb[1], tbrb[2]
        ntrf[2], ntrf[1], ntrf[0] = tbrf[0], tbrf[1], tbrf[2]
        
        n = RubiksState(self.tlf.copy(), self.blf.copy(), ntrf, nbrf, self.tlb.copy(), self.blb.copy(), ntrb, nbrb)
               #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def R2(self):
        """ Correcting move: clockwise rotation

		Yet again, seems to already be in proper form standardised by Rubik's cube rules. Facing any of the six sides directly, counter-clockwise rotation for inverse, clockwise for all other

		TRF -> BRB
		BRB -> TRF
		BRF -> TRB
		TRB -> BRF
		(R2)  """
        nbrb, ntrf, ntrb, nbrf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        tbrb, ttrf, ttrb, tbrf = self.blb, self.trf, self.trb, self.brf
        
        nbrb[0], nbrb[1], nbrb[2] = ntrf[0], ntrf[1], ntrf[2]
        ntrf[0], ntrf[1], ntrf[2] = tbrb[0], tbrb[1], tbrb[2]
        ntrb[0], ntrb[1], ntrb[2] = tbrf[0], tbrf[1], tbrf[2]
        nbrf[0], nbrf[1], nbrf[2] = ttrb[0], ttrb[1], ttrb[2]
        
        n = RubiksState(self.tlf.copy(), self.blf.copy(), ntrf, nbrf, self.tlb.copy(), self.blb.copy(), ntrb, nbrb)
        return n
    def Rinv(self):
        """ Correcting move: counter-clockwise rotation

		Yet again, it seems I had the correct matrix computations for the move at first.

		BRF -> BRB
		BRB -> TRB
		TRB -> TRF
		TRF -> BRF
		(R inverse) """
        ttrf, tbrf, ttrb, tbrb = self.trf, self.brf, self.trb, self.brb
        ntrf, nbrf, ntrb, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        nbrb[0], nbrb[1], nbrb[2] = tbrf[2], tbrf[1], tbrf[0]
        ntrb[0], ntrb[1], ntrb[2] = tbrb[2], tbrb[1], tbrb[0]
        ntrf[0], ntrf[1], ntrf[2] = ttrb[2], ttrb[1], ttrb[0]
        nbrf[0], nbrf[1], nbrf[2] = ttrf[2], ttrf[1], ttrf[0]

        n = RubiksState(self.tlf.copy(), self.blf.copy(), ntrf, nbrf, self.tlb.copy(), self.blb.copy(), ntrb, nbrb)
        return n
    def U(self):
    	""" Correcting move: clockwise rotation


                TLF -> TLB
                TLB -> TRB
                TRB -> TRF
                TRF -> TLF
                (U) """
    	ntlf, ntlb, ntrf, ntrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
    	ttlf, ttrf, ttlb, ttrb = self.tlf, self.trf, self.tlb, self.trb
    	ntlb[0], ntlb[2], ntlb[1] = ttlf[0], ttlf[1], ttlf[2]
    	ntrb[0], ntrb[2], ntrb[1] = ttlb[0], ttlb[1], ttlb[2]
    	ntrf[0], ntrf[2], ntrf[1] = ttrb[0], ttrb[1], ttrb[2]
    	ntlf[0], ntlf[2], ntlf[1] = ttrf[0], ttrf[1], ttrf[2]
    	
    	# This may be incorrect, I may have to do some auditing / testing for coherency
    	n = RubiksState(ntlf, self.blf, ntrf, self.brf, ntlb, self.blb, ntrb, self.brb)
    	return n
    def U2(self):
        """ Correcting move: clockwise rotation
				Seems these are already in correct form
                TLF -> TRB
                TRB -> TLF
                TRF -> TLB
                TLB -> TRF
                (U2) """
        ntrb, ntlf, ntlb, ntrf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttrb, ttlf, ttlb, ttrf = self.trb, self.tlf, self.tlb, self.trb
        ntrb[0], ntrb[1], ntrb[2] = ttlf[0], ttlf[1], ttlf[2]
        ntlf[0], ntlf[1], ntlf[2] = ttrb[0], ttrb[1], ttrb[2]
        ntlb[0], ntlb[1], ntlb[2] = ttrf[0], ttrf[1], ttrf[2]
        ntrf[0], ntrf[1], ntrf[2] = ttlb[0], ttlb[1], ttlb[2]
        n = RubiksState(ntlf, self.blf, ntrf, self.brf, ntlb, self.blb, ntrb, self.brb)
        return n
    def Uinv(self):
        """ Correcting move: counter-clockwise rotation
				TRF -> TRB
				TRB -> TLB
				TLB -> TLF
				TLF - TRF
                (U inverse) """
        ntlf, ntlb, ntrf, ntrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlf, ttrf, ttlb, ttrb = self.tlf, self.trf, self.tlb, self.trb
        ntrb[0], ntrb[2], ntrb[1] = ttrf[0], ttrf[1], ttrf[2]
        ntlb[0], ntlb[2], ntlb[1] = ttrb[0], ttrb[1], ttrb[2]
        ntlf[0], ntlf[2], ntlf[1] = ttlb[0], ttlb[1], ttlb[2]
        ntrf[0], ntrf[2], ntrf[1] = ttlf[0], ttlf[1], ttlf[2]
        
        n = RubiksState(ntlf, self.blf, ntrf, self.brf, ntlb, self.blb, ntrb, self.brb)
        return n
    
    def D(self):
        """ BLF to BRF, BRF to BRB, BRB to BLB, BLB to BLF """
        nblf, nblb, nbrf, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        tblf, tbrf, tbrb, tblb = self.blf, self.brf, self.brb, self.blb
        nbrf[0], nbrf[1], nbrf[2] = tblf[0], tblf[2], tblf[1]
        nbrb[0], nbrb[1], nbrb[2] = tbrf[0], tbrf[2], tbrf[1]
        nblb[0], nblb[1], nblb[2] = tbrb[0], tbrb[2], tbrb[1]
        nblf[0], nblf[1], nblf[2] = tblb[0], tblb[2], tblb[1]
        
        n = RubiksState(self.tlf, nblf, self.trf, nbrf, self.tlb, nblb, self.trb, nbrb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
 
    def Dinv(self):
        """ BLF to BLB, BLB to BRB, BRB to BRF, BRF to BLF """
        nblf, nblb, nbrf, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        tblf, tbrf, tbrb, tblb = self.blf, self.brf, self.brb, self.blb
        nblb[0], nblb[1], nblb[2] = tblf[0], tblf[2], tblf[1]
        nbrb[0], nbrb[1], nbrb[2] = tblb[0], tblb[2], tblb[1]
        nbrf[0], nbrf[1], nbrf[2] = tbrb[0], tbrb[2], tbrb[1]
        nblf[0], nblf[1], nblf[2] = tbrf[0], tbrf[2], tbrf[1]
        
        n = RubiksState(self.tlf, nblf, self.trf, nbrf, self.tlb, nblb, self.trb, nbrb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
        
    def D2(self):
        """ BLF to BRB, BRB to BLF, BRF to BLB, BLB to BRF """
        nbrb, nblf, nblb, nbrf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        tblf, tbrb, tbrf, tbrb = self.blf, self.brb, self.brf, self.brb
        
        n = RubiksState(self.tlf, nblf, self.trf, nbrf, self.tlb, nblb, self.trb, nbrb)
        return n
    def F(self):
        """ TLF to BLF, BLF to BRF, BRF to TRF, TRF to TLF """
        ntlf, nblf, ntrf, nbrf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlf, ttrf, tblf, tbrf = self.tlf, self.trf, self.blf, self.brf
        nblf[0], nblf[1], nblf[2] = ttlf[1], ttlf[0], ttlf[2]
        nbrf[0], nbrf[1], nbrf[2] = tblf[1], tblf[0], tblf[2]
        ntrf[0], ntrf[1], ntrf[2] = tbrf[1], tbrf[0], tbrf[2]
        ntlf[0], ntlf[1], ntlf[2] = ttrf[1], ttrf[0], ttrf[2]
        
        n = RubiksState(ntlf, nblf, ntrf, nbrf, self.tlb, self.blb, self.trb, self.brb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def F2(self):
        """ TLF to BRF, BRF to TLF, TRF to BLF, BLF to TRF """
        # Edit here
        
        n = RubiksState(ntlf, nblf, ntrf, nbrf, self.tlb, self.blb, self.trb, self.brb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def Finv(self):
        """ TLF to TRF, TRF to BRF, BRF to BLF, BLF to TLF """
        ntlf, nblf, ntrf, nbrf = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlf, ttrf, tblf, tbrf = self.tlf, self.trf, self.blf, self.brf
        ntrf[0], ntrf[1], ntrf[2] = ttlf[1], ttlf[0], ttlf[2]
        nbrf[0], nbrf[1], nbrf[2] = ttrf[1], ttrf[0], ttrf[2]
        nblf[0], nblf[1], nblf[2] = tbrf[1], tbrf[0], tbrf[2]
        ntlf[0], ntlf[1], ntlf[2] = tblf[1], tblf[0], tblf[2]

        n = RubiksState(ntlf, nblf, ntrf, nbrf, self.tlb, self.blb, self.trb, self.brb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def B(self):
        """ TLB to BLB, BLB to BRB, BRB to TRB, TRB to TLB """
        ntlb, nblb, ntrb, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlb, tblb, ttrb, tbrb = self.tlb, self.blb, self.trb, self.brb
        nblb[0], nblb[1], nblb[2] = ttlb[1], ttlb[0], ttlb[2]
        nbrb[0], nbrb[1], nbrb[2] = tblb[1], tblb[0], tblb[2]
        ntrb[0], ntrb[1], ntrb[2] = tbrb[1], tbrb[0], tbrb[2]
        ntlb[0], ntlb[1], ntlb[2] = ttrb[1], ttrb[0], ttrb[2]
        
        n = RubiksState(self.tlf, self.blf, self.trf, self.brf, ntlb, nblb, ntrb, nbrb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def B2(self):
        """ TLB to BRB, BRB to TLB, TRB to BLB, BLB to TRB """
        # Edit here
        n = RubiksState(self.tlf, self.blf, self.trf, self.brf, ntlb, nblb, ntrb, nbrb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    def Binv(self):
        """ BLB to TLB, TLB to TRB, TRB to BRB, BRB to BLB"""
        ntlb, nblb, ntrb, nbrb = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        ttlb, tblb, ttrb, tbrb = self.tlb, self.blb, self.trb, self.brb
        ntlb[1], ntlb[0], ntlb[2] = tblb[0], tblb[1], tblb[2] 
        ntrb[1], ntrb[0], ntrb[2] = ttlb[0], ttlb[1], ttlb[2]
        nbrb[1], nbrb[0], nbrb[2] = ttrb[0], ttrb[1], ttrb[2]
        nblb[1], nblb[0], nblb[2] = tbrb[0], tbrb[1], tbrb[2]

        n = RubiksState(self.tlf, self.blf, self.trf, self.brf, ntlb, nblb, ntrb, nbrb)
        #tlf, blf, trf, brf, tlb, blb, trb, brb, moves
        return n
    
    #def is_solved(self):
#        if self.blb == ['Y', 'O', 'B'] and self.tlb == ['W', 'O', 'B'] and self.brb == ['Y', 'R', 'B'] and self.trb == ['W', 'R', 'B'] and self.blf == ['Y', 'O', 'G'] and self.tlf == ['W', 'O', 'G'] and self.brf == ['Y', 'R', 'G'] and self.trf == ['W', 'R', 'G']:
#            print("Solved: {}".format(self.moves))
#            return True
#            exit(1)
#        if self.front_face == ['G', 'G', 'G', 'G'] and self.back_face == ['B', 'B', 'B', 'B'] and self.left_face == ['O', 'O', 'O', 'O'] and self.right_face == ['R', 'R', 'R', 'R'] and self.up_face == ['W', 'W', 'W', 'W'] and self.down_face == ['Y', 'Y', 'Y', 'Y']:
#            print("Solved: {}".format(self.moves))
#            return True)


INVERSE_MOVES = {
    "L": "Linv", "Linv": "L", "L2": "L2",
    "R": "Rinv", "Rinv": "R", "R2": "R2",
    "U": "Uinv", "Uinv": "U", "U2": "U2", 
    "D": "Dinv", "Dinv": "D",
    "F": "Finv", "Finv": "F",
    "B": "Binv", "Binv": "B",
}

#INVERSE_MOVES = {
#    "L": "Linv", "Linv": "L", "L2": "L2",
#    "R": "Rinv", "Rinv": "R", "R2": "R2",
#    "U": "Uinv", "Uinv": "U", "U2": "U2",
#    "D": "Dinv", "Dinv": "D", "D2": "D2",
#    "F": "Finv", "Finv": "F", "F2": "F2",
#    "B": "Binv", "Binv": "B", "B2": "B2",
#} 

#Implement the L2, R2, U2, D2, F2, B2 in due course

def state_key(state: RubiksState) -> tuple:
    
    return (
        tuple(state.tlf), tuple(state.blf), tuple(state.trf), tuple(state.brf),
        tuple(state.tlb), tuple(state.blb), tuple(state.trb), tuple(state.brb),
    )

def solve_2x2(start: RubiksState, solved: RubiksState) -> list[str]:
 #   if start.orientation == solved.orientation:
#    	print("Cube is already solved")
#    	return []
    if state_key(start) == state_key(solved):
        return []

    forward_visited = {state_key(start): []}
    backward_visited = {state_key(solved): []}

    forward_q = deque([start])
    backward_q = deque([solved])

    while forward_q and backward_q:
        for _ in range(len(forward_q)):
            curr = forward_q.popleft()
            curr_path = forward_visited[state_key(curr)]
#            print(curr.orientation)
            for move_name in INVERSE_MOVES:
                nxt = getattr(curr, move_name)()
                key = state_key(nxt)
                if key not in forward_visited:
                    new_path = curr_path + [move_name]
                    if key in backward_visited:
                        rev_back = [INVERSE_MOVES[m] for m in reversed(backward_visited[key])]
                        return new_path + rev_back
                    forward_visited[key] = new_path
                    forward_q.append(nxt)

        for _ in range(len(backward_q)):
            curr = backward_q.popleft()
            curr_path = backward_visited[state_key(curr)]
#            print(curr.orientation)
            for move_name in INVERSE_MOVES:
                nxt = getattr(curr, move_name)()
                key = state_key(nxt)
                if key not in backward_visited:
                    new_path = curr_path + [move_name]
                    if key in forward_visited:
                        rev_back = [INVERSE_MOVES[m] for m in reversed(new_path)]
                        return forward_visited[key] + rev_back
                    backward_visited[key] = new_path
                    backward_q.append(nxt)

    return []

def input_faces():
	tlf, blf, trf, brf =  ["", "", ""],  ["", "", ""],  ["", "", ""],  ["", "", ""]
	tlb, blb =  ["", "", ""],  ["", "", ""]
	trb, brb =  ["", "", ""],  ["", "", ""]
	print("W for White, O for Orange, G for Green, R for Red, B for Blue, Y for Yellow")
	tlf[2], trf[2], blf[2], brf[2] = input("Enter the FRONT face: ").split(" ")
	tlb[1], tlf[1], blb[1], blf[1] = input("Enter the LEFT face: ").split(" ")
	trf[1], trb[1], brf[1], brb[1] = input("Enter the RIGHT face: ").split(" ")
	trb[2], tlb[2], brb[2], blb[2] = input("Enter the BACK face: ").split(" ")
	trf[0], tlf[0], trb[0], tlb[0]= input("Enter the UP face: ").split(" ")
	blf[0], brf[0], blb[0], brb[0] = input("Enter the DOWN face: ").split(" ")
#	print(" Lists are equal: {}".format([tlf, blf, trf, brf, tlb, blb, trb, brb] == ["W", "O", "G"], ["Y", "O", "G"], ["W","R","G"],["Y","R","G"],["W","O","B"], ["Y","O","B"], ["W","R","B"], ["Y","R","B"]))
#	print("BRF == BRF: {}".format(brf == ["Y", "R", "G"]))
	#W for White, O for Orange, G for Green, R for Red, B for Blue, Y for Yellow
	rubiks_working = RubiksState(tlf, blf, trf, brf, tlb, blb, trb, brb)
	print("Rubiks Working Orientation: {}".format(rubiks_working.orientation))
#	rubiks_working = RubiksState(["W", "O", "G"], ["Y", "O", "G"], ["W","R","G"],["Y","R","G"],["W","O","B"], ["Y","O","B"], ["W","R","B"], ["Y","R","B"])
	rubiks_solved = RubiksState(["W", "O", "G"], ["Y", "O", "G"], ["W","R","G"],["Y","R","G"],["W","O","B"], ["Y","O","B"], ["W","R","B"], ["Y","R","B"])
	print("Rubiks Solved Orientation: {}".format(rubiks_solved.orientation))
	
	print(solve_2x2(rubiks_working, rubiks_solved))
input_faces()

#rS = RubiksState(["W", "O", "G"], ["R", "G", "W"],  ["B", "W", "O"], ["R", "B", "W"], ["B", "Y", "R"], ["G", "Y", "R"], ["B", "Y", "O"], ["Y", "O", "G"])

#rS2 = RubiksState(["W", "O", "G"], ["Y", "O", "G"], ["W","R","G"],["Y","R","G"],["W","O","B"], ["Y","O","B"], ["W","R","B"], ["Y","R","B"])
#self.blb == ['Y', 'O', 'B'] and self.tlb == ['W', 'O', 'B'] and self.brb == ['Y', 'R', 'B'] and self.trb == ['W', 'R', 'B'] and self.blf == ['Y', 'O', 'G'] and self.tlf == ['W', 'O', 'G'] and self.brf == ['Y', 'R', 'G'] and self.trf == ['W', 'R', 'G']

#print(solve_2x2(rS, rS2))

""" W for White, O for Orange, G for Green, R for Red, B for Blue, Y for Yellow
Enter the FRONT face: G G G G
Enter the LEFT face: O O O O
Enter the RIGHT face: R R R R
Enter the BACK face: B B B B
Enter the UP face: W W W W
Enter the DOWN face: Y Y Y Y
Rubiks Working Orientation: [['G', 'G', 'G', 'G'], ['O', 'O', 'O', 'O'], ['R', 'R', 'R', 'R'], ['B', 'B', 'B', 'B'], ['W', 'W', 'W', 'W'], ['Y', 'Y', 'Y', 'Y']]
Rubiks Solved Orientation: [['G', 'G', 'G', 'G'], ['O', 'O', 'O', 'O'], ['R', 'R', 'R', 'R'], ['B', 'B', 'B', 'B'], ['W', 'W', 'W', 'W'], ['Y', 'Y', 'Y', 'Y']]
[]

[Program finished]

"""