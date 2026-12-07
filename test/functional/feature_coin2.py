#!/usr/bin/env python3
# Copyright (c) 2026-present The Bitcoin Core developers
# Distributed under the MIT software license, see the accompanying
# file COPYING or http://www.opensource.org/licenses/mit-license.php.
"""Test the Bitcoin 2.0 development chain parameters."""

from test_framework.p2p import P2PInterface
from test_framework.test_framework import BitcoinTestFramework
from test_framework.util import assert_equal


GENESIS_HASH = "3d6bbb56486542307f5e3c18793bc2defc6532481f087f11f2078ae8fa29510b"


class Coin2Test(BitcoinTestFramework):
    def set_test_params(self):
        self.chain = "coin2"
        self.num_nodes = 1

    def run_test(self):
        node = self.nodes[0]
        info = node.getblockchaininfo()
        assert_equal(info["chain"], "coin2")
        assert_equal(info["blocks"], 0)
        assert_equal(info["bestblockhash"], GENESIS_HASH)

        node.add_p2p_connection(P2PInterface())
        template = node.getblocktemplate({"rules": ["segwit"]})
        assert_equal(template["coinbasevalue"], 50 * 100_000_000)


if __name__ == "__main__":
    Coin2Test(__file__).main()
