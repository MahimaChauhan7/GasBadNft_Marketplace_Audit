/*
 * Certora Formal Verification Spec for NftMock
 */ 
using NftMock as nft;



methods {
    function mint() external; // This isn't env free because this will block ETH sent with this call. Whenever you work with a non env free function, the first argument that you passed it has to be e or has to be some environment 
    function totalSupply() external returns(uint256) envfree ; // This is envfree because it's a view function, and the env doesn't matter
    function balanceOf(address) external returns(uint) envfree;
}

// Invariant 
// In order for this to pass, we need our conf to accept trivial invariant checks... but we don't want trivial invariant checks! 
// invariant totalSupplyIsNotNegative() // trivial invariant check failed post-state assertion is trivially true
//     totalSupply() >= 0;

// rule minting_mints_one_nft() {
//     // Arrange 
//     env e;  // This says, okay e is now going to represent all of the environments of calling. 
//     address minter; 
//     require e.msg.value == 0; 
//     require e.msg.sender == minter; 
//     mathint balanceBefore = nft.balanceOf(minter); 


//     //Act 
//     currentContract.mint(e); 


//     //Assert 
//     assert to_mathint(nft.balanceOf(minter)) == balanceBefore + 1, "Only 1 NFT should be minted";
// }
rule no_change_to_total_supply(method f){
    uint256 totalSupplyBefore = totalSupply(); 

    env e; 
    calldataarg arg; 

    f(e, arg); 
 

    assert totalSupply() == totalSupplyBefore, "Total supply should not change"; 

}

