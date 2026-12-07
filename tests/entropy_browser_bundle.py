"""Test-only module inliner. Production uses normal ES modules and real workers."""
import re

def inline(path):
    return re.sub(r'\bexport\s+(?=(?:const|function|class)\s)','',re.sub(r'^import .*?;\n','',path.read_text(),flags=re.M))

def module(path, names):
    return 'const {'+names+'}=(()=>{\n'+inline(path)+'\nreturn {'+names+'};\n})();\n'

def entropy_bundle(assets):
    return ''.join([
        module(assets/'entropy-presets.mjs','ENTROPY_PRESETS,DEFAULT_PRESET,DEFAULT_ENTROPY,MIN_ENTROPY,MAX_ENTROPY,CATALOG_CAPACITY,formatBits,presetById,validEntropy,validRedundancy'),
        module(assets/'math-format.mjs','formatLogNumber,formatUniformGuessProbability,formatSpaceCardinality,formatUnicity,formatCrossing,parseRedundancy'),
        module(assets/'entropy-ui.mjs','mountEntropyControl,mountRedundancyControl,mountInventory')
    ])
