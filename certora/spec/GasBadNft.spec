/*
 * Certora Formal Verification Spec for GasBadNftMarketplace
 *
 * This spec is technically unsound because we make summaries about the functions, and are using optimistic fallback
 */ 
 using GasBadNftMarketplace as gasBadNftMarketplace; 
 using NFTMarketplace as nFTMarketplace

methods {
    function listItem(address nftAddress, uint256 tokenId, uint256 price) external;
    function currentContract.getListing(address nftAddress, uint256 tokenId) external returns (INftMarketplace.Listing) envfree;
    function currentContract.getProoceeds(address seller) external return uint256 envfree; 
    function safeTransferFrom(address, address, uint256) external => DISPATCHER(true); 
    //use nft.Mock.safeTransferFrom for all safeTransferFrom calls 
    function _.safeTransferFrom(address, address, uint256) external => DISPATCHER(true);  // saying tha always use safeTransferFrom from nftmarketpalce. 
    function _.onERC721Received(address, address, uint256) external => DISPATCHER(true);  //always(1)
    function getListing(address nftAddress, uint256 tokenId) external view returns (INftMarketplace.Listing) envfree;


}

persistent ghost mathint listingUpdatesCount {
    init_state axiom listingUpdatesCount == 0; // axiom(similar to require) tell it is always true. The intial state will be 0
}

persistent ghost mathint log4Count {
    init_state axiom log4Count == 0; 
}
hook Sstore s_listings[KEY address nftAddress][KEY uint256 tokenId].price uint256 price (uint256 old_value) {
    listingUpdatesCount = listingUpdatesCount + 1; 
}

hook LOG4(uint offset, uint length, bytes32 t1, bytes32 t2, bytes32 t3, bytes32 t4) uint v {
    log4Count = log4Count + 1; 
}

invariant anytime_mapping_updated_emit_event()
    listingUpdatesCount <= log4Count;

rule calling_any_function_should_result_in_each_contract_having_the_same_state(method f, method f2){
    require(f.selector == f2.selector); 

    // 1. Going to call the same function on NFTMarketplace and GasBad 
    // 2. Compare the getter functions of both to conclude they are the same 
    env e; 
    calldataarg args; 
    address listingAddress; 
    uint256 tokenId; 
    address seller; 
    //required condition 
    require(gasBadNftMarketplace.getProoceeds(e, seller) == nFTMarketplace.getProoceeds(e, seller)); 
    require(gasBadNftMarketplace.getListing(e, listingAddress, tokenId).price  == nFTMarketplace.getListing(e, listingAddress, tokenId).price);
    require(gasBadNftMarketplace.getListing(e, listingAddress, tokenId).seller  == nFTMarketplace.getListing(e, listingAddress, tokenId).seller);
    // ACT 
    gasBadNftMarketplace.f(e, arg); 
    nFTMarketplace.f2(e, arg); 
    assert(gasBadNftMarketplace.getProoceeds(e, seller) == nFTMarketplace.getProoceeds(e, seller)); 
    assert(gasBadNftMarketplace.getListing(e, listingAddress, tokenId).price  == nFTMarketplace.getListing(e, listingAddress, tokenId).price); 
    assert(gasBadNftMarketplace.getListing(e, listingAddress, tokenId).seller  == nFTMarketplace.getListing(e, listingAddress, tokenId).seller); 




}