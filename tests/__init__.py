#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import pytest
import ughost as gs
import utilo

ughost = pytest.mark.skipif(not gs.HAS_GHOST, reason='require ughost')
exists = lambda x: pytest.mark.skipif(
    not utilo.exists(x),
    reason=f'require {x}',
)
