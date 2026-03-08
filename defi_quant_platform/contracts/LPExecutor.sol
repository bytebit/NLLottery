
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract LPExecutor {

    address public owner;

    constructor() {
        owner = msg.sender;
    }

    modifier onlyOwner(){
        require(msg.sender == owner, "not owner");
        _;
    }

    function execute(address target, bytes calldata data)
        external
        onlyOwner
        returns (bytes memory)
    {
        (bool success, bytes memory result) = target.call(data);
        require(success, "tx failed");
        return result;
    }
}
