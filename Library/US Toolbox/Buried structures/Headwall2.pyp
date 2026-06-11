<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander TextId="22" Text="Wing walls">
                <Node ID="ccbtbxrcpatstwvrxevuasutyyydqeqv" />
                <Node ID="wdqqtdparvratqqqbqyxfyudevypytet" />
                <Node ID="ppqexcaxqaqqtpdxbvqqaysqfdxvvsay" />
                <Node ID="cpevfsurrvuttdbrbvabfrdesyvreaap" />
            </Expander>
            <Expander TextId="23" Text="Floor">
                <Node ID="bxscbqttqscwtwysaswsspatubywaxsf" />
                <Node ID="eywarbbbsradteaxbcepepxyfxarvuay" />
                <Node ID="ufvbvefdswystsbwxaxxsxwduawexcrt" />
                <Node ID="bvqpuxspdfxvtvaexffwuacttpafdady" />
                <Node ID="wefytdsdxxbvtcvdbcfaexrabraswyxr" />
            </Expander>
            <Expander TextId="24" Text="Opening">
                <Node ID="tauxdceftwrttfweyybsxqbrueybsdsf" />
                <Node ID="rdadrwsxccbftswfbvarxxevpeqwfpvv" />
                <Node ID="rvwcyscavepftdbfxypsrpcsyvbbtqws" />
            </Expander>
            <Expander TextId="25" Text="Culvert">
                <Node ID="efdxarsysayftebtyfuaqaaysxewcbev" />
                <Node ID="fewtaaevfwvatpdcbcpxatcuucaxvadr" />
                <Node ID="xycpvvrcuseptbcyxbtxefpdveawvyds" />
            </Expander>
            <Expander TextId="26" Text="Pipe">
                <Node ID="txqsxpvtvufwtparyqxyxvcdvtbauupw" />
                <Node ID="xtdvstvrtxuetxftavasdccutdtsescx" />
                <Node ID="cceaereuvfsxtwbcaqprsurewabvdvtf" />
            </Expander>
            <Expander TextId="27" Text="Headwall">
                <Node ID="fwweceafpttbtvrpbdxxebrbbvwuqyac" />
                <Node ID="fpdqyaeqteeutcbaxccpdeywsqrqtxrw" />
                <Node ID="fydddrwwdseetrcxaucxedyxavftfqvu" />
            </Expander>
        </Tab>
        <Tab IsDefault="true" Text="Unassigned">
            <Expander Text="Length Input">
                <Node ID="qpfdfeqrcebyttxaauybxyrcuxyavexw" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>True</VSPlacementPointInput>
        <VSMultiPlacement>True</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Headwall2.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeAngleInput.pypsub</PyP>
        <Uuid>a142ae78-2e3e-40a3-8864-d577cc97826c</Uuid>
        <Name>&gt;&gt;wall angle</Name>
        <Enabled>True</Enabled>
        <ID>ccbtbxrcpatstwvrxevuasutyyydqeqv</ID>
        <DefaultValues>
            <DefaultValue Name="Angle" Text="Wall angle">30.0</DefaultValue>
            <DefaultValue Name="Min">0.0</DefaultValue>
            <DefaultValue Name="Max">75.0</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;start height</Name>
        <Enabled>True</Enabled>
        <ID>wdqqtdparvratqqqbqyxfyudevypytet</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Start height">1625.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;end height</Name>
        <Enabled>True</Enabled>
        <ID>ppqexcaxqaqqtpdxbvqqaysqfdxvvsay</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="End height">304.8</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;wall thickness</Name>
        <Enabled>True</Enabled>
        <ID>cpevfsurrvuttdbrbvabfrdesyvreaap</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Wall thickness">152.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;slab thickness</Name>
        <Enabled>True</Enabled>
        <ID>bxscbqttqscwtwysaswsspatubywaxsf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Slab thickness">203.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;slab length</Name>
        <Enabled>True</Enabled>
        <ID>eywarbbbsradteaxbcepepxyfxarvuay</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Slab length">2438.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;&gt;include apron</Name>
        <Enabled>True</Enabled>
        <ID>ufvbvefdswystsbwxaxxsxwduawexcrt</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include apron">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;apron length</Name>
        <Enabled>True</Enabled>
        <ID>bvqpuxspdfxvtvaexffwuacttpafdady</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Apron length">152.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="ufvbvefdswystsbwxaxxsxwduawexcrt" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;apron height</Name>
        <Enabled>True</Enabled>
        <ID>wefytdsdxxbvtcvdbcfaexrabraswyxr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Apron height">127.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="ufvbvefdswystsbwxaxxsxwduawexcrt" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;hole count</Name>
        <Enabled>True</Enabled>
        <ID>rdadrwsxccbftswfbvarxxevpeqwfpvv</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Opening count">2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>&gt;&gt;opening type</Name>
        <Enabled>True</Enabled>
        <ID>tauxdceftwrttfweyybsxqbrueybsdsf</ID>
        <DefaultValues>
            <DefaultValue Name="ListSelector" Text="Opening Type">2</DefaultValue>
            <DefaultValue Name="RadioButton1" Text="Culvert" />
            <DefaultValue Name="RadioButton2" Text="Pipe" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects1">
                <Link NodeId="rdadrwsxccbftswfbvarxxevpeqwfpvv" Name="Value" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="rdadrwsxccbftswfbvarxxevpeqwfpvv" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;hole spacing</Name>
        <Enabled>True</Enabled>
        <ID>rvwcyscavepftdbfxypsrpcsyvbbtqws</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Opening spacing">1727.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>qyqdtpescffrtdssaddxttuuqewvbvqd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tauxdceftwrttfweyybsxqbrueybsdsf" Name="ListSelector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorNot.pypsub</PyP>
        <Uuid>02226CAE-72BC-49C8-8D84-C13F5ED57970</Uuid>
        <Name>OperatorNot</Name>
        <Enabled>True</Enabled>
        <ID>puevdbadxsrrteeaadvxxctypystfpfw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="qyqdtpescffrtdssaddxttuuqewvbvqd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;clear span</Name>
        <Enabled>True</Enabled>
        <ID>fewtaaevfwvatpdcbcpxatcuucaxvadr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Clear span">1524.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="puevdbadxsrrteeaadvxxctypystfpfw" Name="NotValue" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;clear height</Name>
        <Enabled>True</Enabled>
        <ID>efdxarsysayftebtyfuaqaaysxewcbev</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Clear height">1219.2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="fewtaaevfwvatpdcbcpxatcuucaxvadr" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;chamfer</Name>
        <Enabled>True</Enabled>
        <ID>xycpvvrcuseptbcyxbtxefpdveawvyds</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Chamfer">152.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="efdxarsysayftebtyfuaqaaysxewcbev" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;inner diameter</Name>
        <Enabled>True</Enabled>
        <ID>xtdvstvrtxuetxftavasdccutdtsescx</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Inner diameter">1066.8</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="qyqdtpescffrtdssaddxttuuqewvbvqd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;outer diameter</Name>
        <Enabled>True</Enabled>
        <ID>txqsxpvtvufwtparyqxyxvcdvtbauupw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Outter diameter">1371.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="xtdvstvrtxuetxftavasdccutdtsescx" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;step depth</Name>
        <Enabled>True</Enabled>
        <ID>cceaereuvfsxtwbcaqprsurewabvdvtf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Step depth">127.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="txqsxpvtvufwtparyqxyxvcdvtbauupw" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;headwall depth</Name>
        <Enabled>True</Enabled>
        <ID>fwweceafpttbtvrpbdxxebrbbvwuqyac</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Headwall depth">254.0</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;headwall height</Name>
        <Enabled>True</Enabled>
        <ID>fpdqyaeqteeutcbaxccpdeywsqrqtxrw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Headwall height">1625.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;headwall width</Name>
        <Enabled>True</Enabled>
        <ID>fydddrwwdseetrcxaucxedyxavftfqvu</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Headwall width">3657.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>qpfdfeqrcebyttxaauybxyrcuxyavexw</ID>
        <DefaultValues>
            <DefaultValue Name="Length">1.5875</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>uawreqdbsyqptxvuaexptetweqywqsrt</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="fydddrwwdseetrcxaucxedyxavftfqvu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Trigonometry\NodeCosine.pypsub</PyP>
        <Uuid>rrdrbycyqvefttapxexedddstyexvxaa</Uuid>
        <Name>Cosine</Name>
        <Enabled>True</Enabled>
        <ID>ceyurftcsdxrtsrrbbrvpefbtavuyffw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Angle">
                <Link NodeId="ccbtbxrcpatstwvrxevuasutyyydqeqv" Name="Angle" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>fxyxuyqsssuqtwtbyyfuysqwbfrccbtx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="eywarbbbsradteaxbcepepxyfxarvuay" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="ceyurftcsdxrtsrrbbrvpefbtavuyffw" Name="Cosine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>xfxcwsyrtawuttasaqtebcrebcqxebvb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPointXPosition">1016</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1018</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="cpevfsurrvuttdbrbvabfrdesyvreaap" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="fxyxuyqsssuqtwtbyyfuysqwbfrccbtx" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="wdqqtdparvratqqqbqyxfyudevypytet" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionXY.pypsub</PyP>
        <Uuid>cvdedyqdqrfetpsuarpeeqrytcfrptfp</Uuid>
        <Name>FunctionXY</Name>
        <Enabled>True</Enabled>
        <ID>ufsprfuefsuqttawbbsrtyuybrcvafpw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XRange"></DefaultValue>
            <DefaultValue Name="YRange"></DefaultValue>
            <DefaultValue Name="Function">x / cos(y/180*3.1415926535)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="ccbtbxrcpatstwvrxevuasutyyydqeqv" Name="Angle" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>rufryvydvcrqtrydbvdaecxvdspfcqex</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uawreqdbsyqptxvuaexptetweqywqsrt" Name="Result" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="ufsprfuefsuqttawbbsrtyuybrcvafpw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>aapqbbuvraaytddabutprvrfdeaasutv</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ccbtbxrcpatstwvrxevuasutyyydqeqv" Name="Angle" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>wpvaavqyyvxytcbwxaqdbpwpwayepuwc</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="bxscbqttqscwtwysaswsspatubywaxsf" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="ppqexcaxqaqqtpdxbvqqaysqfdxvvsay" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>ttccrtufstcytuwxaxpucutupvdybrss</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Height" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="wpvaavqyyvxytcbwxaqdbpwpwayepuwc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionXY.pypsub</PyP>
        <Uuid>cvdedyqdqrfetpsuarpeeqrytcfrptfp</Uuid>
        <Name>FunctionXY</Name>
        <Enabled>True</Enabled>
        <ID>spqyxufdsrqptqxcxwvdquubeecdtvwc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XRange"></DefaultValue>
            <DefaultValue Name="YRange"></DefaultValue>
            <DefaultValue Name="Function">atan(x/y)/3.14159*180</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="ttccrtufstcytuwxaxpucutupvdybrss" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Width" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>fypdcqspextdtfqyyydftxaxqxydepus</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Width" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>uquaqbruqsbrtfwcyfqrwuvcfvupwaue</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, 0.0, 1625.6)</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1016</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1018</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="fypdcqspextdtfqyyydftxaxqxydepus" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Height" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Height" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>vpwqdxqewerxtqpxbyvdsubrretyqpfr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ReferencePoint">Point3D(0.0, 0.0, 1625.6)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="XAngle">
                <Link NodeId="spqyxufdsrqptqxcxwvdquubeecdtvwc" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="uquaqbruqsbrtfwcyfqrwuvcfvupwaue" Name="Box" />
            </Constraint>
            <Constraint Name="ReferencePoint.Z">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Height" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>pftwbvwptvbutvwpawbrsdsefdqwbueq</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Box" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="vpwqdxqewerxtqpxbyvdsubrretyqpfr" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>qtrpuswyycaptwssaxaqferypcwcuayr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ReferencePoint" Visible="false" />
            <DefaultValue Name="ReferencePoint.X" Visible="false" />
            <DefaultValue Name="ReferencePoint.Y" Visible="false" />
            <DefaultValue Name="ReferencePoint.Z" Visible="false" />
            <DefaultValue Name="RepeatCount" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ZAngle">
                <Link NodeId="aapqbbuvraaytddabutprvrfdeaasutv" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="pftwbvwptvbutvwpawbrsdsefdqwbueq" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>rafubtyxttwytuttyaxadvtscqdcaabe</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(1652.8236379525, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="qtrpuswyycaptwssaxaqferypcwcuayr" Name="Objects" />
            </Constraint>
            <Constraint Name="FromPoint.X">
                <Link NodeId="rufryvydvcrqtrydbvdaecxvdspfcqex" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetFaceAsPolygon.pypsub</PyP>
        <Uuid>xvbdctpxwcsptdbfxpvqpdpevfsaaxsc</Uuid>
        <Name>GetFaceAsPolygon</Name>
        <Enabled>True</Enabled>
        <ID>dwptfuffduvetvtrbwrpcfuycfwpsbva</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="rafubtyxttwytuttyaxadvtscqdcaabe" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;&gt;flat at top</Name>
        <Enabled>True</Enabled>
        <ID>uexvceceaxcfttwexaewysrarqayfxrx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Flat at top of slop">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPopFront.pypsub</PyP>
        <Uuid>919f89c5-e560-48f4-8925-d2f8c78fb3e4</Uuid>
        <Name>ListPopFront</Name>
        <Enabled>True</Enabled>
        <ID>qxeayxcyaveftuwxxdtyrvybpawvsqec</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="dwptfuffduvetvtrbwrpcfuycfwpsbva" Name="Face.Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListFront.pypsub</PyP>
        <Uuid>wpbppyusyyuatbcpxtfbwprpbavxwbqr</Uuid>
        <Name>ListFront</Name>
        <Enabled>True</Enabled>
        <ID>brutuybaeqsvtpwuatpdferrdubvdrvd</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="qxeayxcyaveftuwxxdtyrvybpawvsqec" Name="PopList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>vrcccauaeewvtsvayxpdrdqrpwwfpaxx</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="qxeayxcyaveftuwxxdtyrvybpawvsqec" Name="PopList" />
                <Link NodeId="brutuybaeqsvtpwuatpdferrdubvdrvd" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListReverse.pypsub</PyP>
        <Uuid>uetuxspabqwwtaerxwtarudubdbvxbyb</Uuid>
        <Name>ListReverse</Name>
        <Enabled>True</Enabled>
        <ID>sbxwxxqcyybstpytbadeapdcbfauqwdu</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vrcccauaeewvtsvayxpdrdqrpwwfpaxx" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolygon3D.pypsub</PyP>
        <Uuid>xrbbpeqcfbqetqtfxeeqvsqvrvpsqrat</Uuid>
        <Name>Polygon3D</Name>
        <Enabled>True</Enabled>
        <ID>dabwrayppfaxtftwafedeucabawrtweq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">5</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="sbxwxxqcyybstpytbadeapdcbfauqwdu" Name="ReverseList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>uewevayesrpvtxvvbvyqwqprrdxubpxq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uawreqdbsyqptxvuaexptetweqywqsrt" Name="Result" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetFaceAsPolygon.pypsub</PyP>
        <Uuid>xvbdctpxwcsptdbfxpvqpdpevfsaaxsc</Uuid>
        <Name>GetFaceAsPolygon</Name>
        <Enabled>True</Enabled>
        <ID>xtqsacdbducvtfxexueceewqacwfrpwb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">5</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="xfxcwsyrtawuttasaqtebcrebcqxebvb" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>raqfrwpsrxtxtpdryqswpttqeauraeeq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(1676.4, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="xtqsacdbducvtfxexueceewqacwfrpwb" Name="Face" />
            </Constraint>
            <Constraint Name="FromPoint.X">
                <Link NodeId="uewevayesrpvtxvvbvyqwqprrdxubpxq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeLoft.pypsub</PyP>
        <Uuid>avbtwxfqwqxttufwbrdydevvpbuubrdu</Uuid>
        <Name>Loft</Name>
        <Enabled>True</Enabled>
        <ID>avdqrbpuefxetavbxaevqyeedvfqayap</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ObjectsToLoft">
                <Link NodeId="dabwrayppfaxtftwafedeucabawrtweq" Name="Polygon" />
                <Link NodeId="raqfrwpsrxtxtpdryqswpttqeauraeeq" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DInYZ.pypsub</PyP>
        <Uuid>cefscyfyecxbtfufyypqepycubxfxdtc</Uuid>
        <Name>Plane3DInYZ</Name>
        <Enabled>True</Enabled>
        <ID>depacafacauetvrybxpsdcsvryaseepx</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMirrorByPlane.pypsub</PyP>
        <Uuid>bqdfudrsqpwvtyysbtaqcbdrqxqsfacc</Uuid>
        <Name>MirrorByPlane</Name>
        <Enabled>True</Enabled>
        <ID>ewudefpppfvatsraxpqyuuvqfefbusad</ID>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToMirror">
                <Link NodeId="avdqrbpuefxetavbxaevqyeedvfqayap" Name="Object" />
            </Constraint>
            <Constraint Name="MirrorPlane">
                <Link NodeId="depacafacauetvrybxpsdcsvryaseepx" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMirrorByPlane.pypsub</PyP>
        <Uuid>bqdfudrsqpwvtyysbtaqcbdrqxqsfacc</Uuid>
        <Name>MirrorByPlane</Name>
        <Enabled>True</Enabled>
        <ID>seubqfxeeycstvxxyurdewtcqcvpssxf</ID>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToMirror">
                <Link NodeId="rafubtyxttwytuttyaxadvtscqdcaabe" Name="Objects" />
            </Constraint>
            <Constraint Name="MirrorPlane">
                <Link NodeId="depacafacauetvrybxpsdcsvryaseepx" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>ayuypdyysxyvtquqbxwvuxxwxfqxxeft</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uexvceceaxcfttwexaewysrarqayfxrx" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="ewudefpppfvatsraxpqyuuvqfefbusad" Name="Object" />
                <Link NodeId="avdqrbpuefxetavbxaevqyeedvfqayap" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="rafubtyxttwytuttyaxadvtscqdcaabe" Name="Objects" />
                <Link NodeId="seubqfxeeycstvxxyurdewtcqcvpssxf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>cfaeywpqxcuctacxxadycaxvuspfbesu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="rafubtyxttwytuttyaxadvtscqdcaabe" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>ufqscrrqyqtvtxycxsdrrbxwdrxcfbrq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="seubqfxeeycstvxxyurdewtcqcvpssxf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>qscufxxqprqutardysxxufxbqpccxrxq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="ewudefpppfvatsraxpqyuuvqfefbusad" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>acurxwdrqrebtarabuvuvpqybxrqvcqt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">3</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="seubqfxeeycstvxxyurdewtcqcvpssxf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>bttewdwwwpastbrryxsssvvrffucbppw</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uexvceceaxcfttwexaewysrarqayfxrx" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="qscufxxqprqutardysxxufxbqpccxrxq" Name="Vertex" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="acurxwdrqrebtarabuvuvpqybxrqvcqt" Name="Vertex" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>qyqcqqcbedfqtadtyswqyfedcsudevpq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="avdqrbpuefxetavbxaevqyeedvfqayap" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>preqebcqqfqytpupauvvrsuucyadxccv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">3</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="rafubtyxttwytuttyaxadvtscqdcaabe" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>tufrtaywxxqqtpetyubvtrqqayucfxct</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="bttewdwwwpastbrryxsssvvrffucbppw" Name="ConditionValue" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="qyqcqqcbedfqtadtyswqyfedcsudevpq" Name="Vertex" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="preqebcqqfqytpupauvvrsuucyadxccv" Name="Vertex" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolygon3D.pypsub</PyP>
        <Uuid>xrbbpeqcfbqetqtfxeeqvsqvrvpsqrat</Uuid>
        <Name>Polygon3D</Name>
        <Enabled>True</Enabled>
        <ID>btqqwtddcyxrtxrdydwxfatswsfscwtp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="cfaeywpqxcuctacxxadycaxvuspfbesu" Name="Vertex" />
                <Link NodeId="ufqscrrqyqtvtxycxsdrrbxwdrxcfbrq" Name="Vertex" />
                <Link NodeId="bttewdwwwpastbrryxsssvvrffucbppw" Name="OutputObject" />
                <Link NodeId="tufrtaywxxqqtpetyubvtrqqayucfxct" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeExtrudeAlongVector.pypsub</PyP>
        <Uuid>farcuwqrtwsstbseyuwssdfbrwvuetvx</Uuid>
        <Name>ExtrudeAlongVector</Name>
        <Enabled>True</Enabled>
        <ID>crsdbcucbtqptvxaarapwfdaecdfqfww</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ExtrusionVector">Vector3D(0.0, 0.0, 203.2)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToExtrude">
                <Link NodeId="btqqwtddcyxrtxrdydwxfatswsfscwtp" Name="Polygon" />
            </Constraint>
            <Constraint Name="ExtrusionVector.Z">
                <Link NodeId="bxscbqttqscwtwysaswsspatubywaxsf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>pcwwtfvceebxtyxryxccwpaeuduxyqex</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="fydddrwwdseetrcxaucxedyxavftfqvu" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="fwweceafpttbtvrpbdxxebrbbvwuqyac" Name="Length" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="fpdqyaeqteeutcbaxccpdeywsqrqtxrw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>Integer Input</Name>
        <Enabled>True</Enabled>
        <ID>fsppcpyebyyftaxryydxrcffacccbxex</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value">1</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorLess.pypsub</PyP>
        <Uuid>EB24FFA2-6ADF-47AB-82D9-BD355ABC5D99</Uuid>
        <Name>OperatorLess</Name>
        <Enabled>True</Enabled>
        <ID>uyewxsrsqrrwtsqcxuqrtqqttqrsrvyq</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="fsppcpyebyyftaxryydxrcffacccbxex" Name="Value" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rdadrwsxccbftswfbvarxxevpeqwfpvv" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>uxsbefartutwtwdvavbywvapvwxrevst</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rdadrwsxccbftswfbvarxxevpeqwfpvv" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>drqwpvwufvfxtercyyewyyetbucqcfeq</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="uxsbefartutwtwdvavbywvapvwxrevst" Name="Result" />
                <Link NodeId="fsppcpyebyyftaxryydxrcffacccbxex" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>qfdyfywfdrwytrseautdfdxxtetuytdx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="drqwpvwufvfxtercyyewyyetbucqcfeq" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rvwcyscavepftdbfxypsrpcsyvbbtqws" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>xwuaevwtdqqatecxawyvbxspwwyspqct</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="qfdyfywfdrwytrseautdfdxxtetuytdx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>cbdbyrsdrdpatceratwedwswbwaycsxe</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xwuaevwtdqqatecxawyvbxspwwyspqct" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>wuycutdwcfbwtpsqycvsetqtyttacdqd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartPoint">Point3D(-863.6, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="EndPoint">Point3D(863.6, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint.X">
                <Link NodeId="cbdbyrsdrdpatceratwedwswbwaycsxe" Name="Result" />
            </Constraint>
            <Constraint Name="EndPoint.X">
                <Link NodeId="xwuaevwtdqqatecxawyvbxspwwyspqct" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>frveuwbrfxfatppubuveaaqebbfbcqwa</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="drqwpvwufvfxtercyyewyyetbucqcfeq" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="wuycutdwcfbwtpsqycvsetqtyttacdqd" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>qfwwtsaypfpatfbsyrrwqqpqvbpuvbqv</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>tapsdupstubxtpaqyfywsfuqxuuarpyv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uyewxsrsqrrwtsqcxuqrtqqttqrsrvyq" Name="LessResult" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="frveuwbrfxfatppubuveaaqebbfbcqwa" Name="Points" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="qfwwtsaypfpatfbsyrrwqqpqvbpuvbqv" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>ddtevyywucwqtwdtawuasdwusdebearb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, 0.0, 203.2)</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="fewtaaevfwvatpdcbcpxatcuucaxvadr" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="fwweceafpttbtvrpbdxxebrbbvwuqyac" Name="Length" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="efdxarsysayftebtyfuaqaaysxewcbev" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="bxscbqttqscwtwysaswsspatubywaxsf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>qxfqvbaeaswptvbvxpbwtrwvupywqxpf</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="qpfdfeqrcebyttxaauybxyrcuxyavexw" Name="Length" />
                <Link NodeId="xycpvvrcuseptbcyxbtxefpdveawvyds" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>tyfedqcxbabxtdybbwcffsbyauwpbtve</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XRange"></DefaultValue>
            <DefaultValue Name="Function">x / cos(45/180*3.14159265)/2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="qxfqvbaeaswptvbvxpbwtrwvupywqxpf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListDoubleInput.pypsub</PyP>
        <Uuid>aycypqdqcvfstyqtyewvrpeybasqwcea</Uuid>
        <Name>ListDoubleInput</Name>
        <Enabled>True</Enabled>
        <ID>tvayxcqeecrptytcyufqyduxvttfuarp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Numbers">[225.0;225.0;45.0;45.0]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>yxytyrurqvrxtdcvxupawctepdufyaex</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(input):    # add the parameter here
    """ implement the script code here """

    return input</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="tvayxcqeecrptytcyufqyduxvttfuarp" Name="Numbers" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListIntegerInput.pypsub</PyP>
        <Uuid>dxytycqtdddwtwepyyfxybecbawtruyd</Uuid>
        <Name>ListIntegerInput</Name>
        <Enabled>True</Enabled>
        <ID>twwqwxftycrutaedyduabxrqsxrsxesu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Numbers">[0;2;4;6]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>cctbvactrdrftxqybyfrusydxuddvpsv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="twwqwxftycrutaedyduabxrqsxrsxesu" Name="Numbers" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ddtevyywucwqtwdtawuasdwusdebearb" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeRectangleObject.pypsub</PyP>
        <Uuid>xscawswrwqyxtyusatccccvvtuqtruwe</Uuid>
        <Name>RectangleObject</Name>
        <Enabled>True</Enabled>
        <ID>ybwsaxubpqcqttqvxacfuvcuuxwvexfy</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Width">1524.0</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1292</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1290</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="tyfedqcxbabxtdybbwcffsbyauwpbtve" Name="Result" />
            </Constraint>
            <Constraint Name="RotationAngle">
                <Link NodeId="yxytyrurqvrxtdcvxupawctepdufyaex" Name="Result" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="cctbvactrdrftxqybyfrusydxuddvpsv" Name="Edge" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>wpcadwpuspextwfuyaptdrfxdxfuxacv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="xycpvvrcuseptbcyxbtxefpdveawvyds" Name="Length" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ybwsaxubpqcqttqvxacfuvcuuxwvexfy" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>sbcpxrycwqcctfpvbrqyqvuatturebqc</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="ddtevyywucwqtwdtawuasdwusdebearb" Name="Box" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="wpcadwpuspextwfuyaptdrfxdxfuxacv" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>axrxettsdwsctbweafquxybdspfcrubb</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xtdvstvrtxuetxftavasdccutdtsescx" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>uvqruqeyayfftayvbfsffqrxvwwfsvty</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="bxscbqttqscwtwysaswsspatubywaxsf" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="axrxettsdwsctbweafquxybdspfcrubb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>xufyredsdfavtudxaeapufwctxvysxyv</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="txqsxpvtvufwtparyqxyxvcdvtbauupw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>tuxbcxsxdftbtdyrxewqbrwbdbxepxcc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 127.0, 736.6)</DefaultValue>
            <DefaultValue Name="CenterPoint.Y" Text="Pipe depth opening" />
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="xufyredsdfavtudxaeapufwctxvysxyv" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.Y">
                <Link NodeId="cceaereuvfsxtwbcaqprsurewabvdvtf" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="uvqruqeyayfftayvbfsffqrxvwwfsvty" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>peaussavuycptfxwxyrcccaftydppprf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 736.6)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="axrxettsdwsctbweafquxybdspfcrubb" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="uvqruqeyayfftayvbfsffqrxvwwfsvty" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>wufdbrvuexavtedxywqxwwtwwxquqdcr</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="tuxbcxsxdftbtdyrxewqbrwbdbxepxcc" Name="Cylinder" />
                <Link NodeId="peaussavuycptfxwxyrcccaftydppprf" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>ObjectSwitcher2</Name>
        <Enabled>True</Enabled>
        <ID>erwqucvcssvvtqbbxafbrtbfsbpqbttr</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ListSelector">
                <Link NodeId="tauxdceftwrttfweyybsxqbrueybsdsf" Name="ListSelector" />
            </Constraint>
            <Constraint Name="Objects1">
                <Link NodeId="sbcpxrycwqcctfpvbrqyqvuatturebqc" Name="Object" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="wufdbrvuexavtedxywqxwwtwwxquqdcr" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>xtbvprravctctaryauqpatfbxutdascd</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ToPoint">
                <Link NodeId="tapsdupstubxtpaqyfywsfuqxuuarpyv" Name="OutputObject" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="erwqucvcssvvtqbbxafbrtbfsbpqbttr" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>ppuqvcwryybbttssauwfvcfqypsbyvtp</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="pcwwtfvceebxtyxryxccwpaeuduxyqex" Name="Box" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="xtbvprravctctaryauqpatfbxutdascd" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>bxduxryfwxbytcxaxucbqxtpdectsyry</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wefytdsdxxbvtcvdbcfaexrabraswyxr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeDoubleInput.pypsub</PyP>
        <Uuid>50abcd26-a099-4589-b320-87a44d46e4de</Uuid>
        <Name>Double Input</Name>
        <Enabled>True</Enabled>
        <ID>qdatavaqssqsttbxypbytwsqcrcvqrra</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorLess.pypsub</PyP>
        <Uuid>EB24FFA2-6ADF-47AB-82D9-BD355ABC5D99</Uuid>
        <Name>OperatorLess</Name>
        <Enabled>True</Enabled>
        <ID>tyyacqwtdcettqaabyeubaavbsuvpeux</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="qdatavaqssqsttbxypbytwsqcrcvqrra" Name="Value" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="ccbtbxrcpatstwvrxevuasutyyydqeqv" Name="Angle" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>dfvppyueerreteusyrpvsepyvsvvbbtw</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="ayuypdyysxyvtquqbxwvuxxwxfqxxeft" Name="OutputObject" />
                <Link NodeId="crsdbcucbtqptvxaarapwfdaecdfqfww" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>dcdtxcrfttwftbfpxwxbbytfcyyuwusq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="ufqscrrqyqtvtxycxsdrrbxwdrxcfbrq" Name="Vertex.Y" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="bvqpuxspdfxvtvaexffwuacttpafdady" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DInXZ.pypsub</PyP>
        <Uuid>wxbccvquttqdtdeearecafaxaqwbyysx</Uuid>
        <Name>Plane3DInXZ</Name>
        <Enabled>True</Enabled>
        <ID>vsxyfpcsedxttwcxbcdbvcwxdwevcqtx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, -2286.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="PlacementPoint.Y">
                <Link NodeId="dcdtxcrfttwftbfpxwxbbytfcyyuwusq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutBRepWithPlane.pypsub</PyP>
        <Uuid>edsaryxfbqsfteceyuydydyeydaxvprd</Uuid>
        <Name>CutBRepWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>vurtsybstdbbtxtvaadfrrxxwdssrrar</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="BRep">
                <Link NodeId="dfvppyueerreteusyrpvsepyvsvvbbtw" Name="Object" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="vsxyfpcsedxttwcxbcdbvcwxdwevcqtx" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetFaceAsBRep.pypsub</PyP>
        <Uuid>ueqtfftpxcedtfwvbspperepfcccvxct</Uuid>
        <Name>GetFaceAsBRep</Name>
        <Enabled>True</Enabled>
        <ID>utysssacuutctfrdyqbcbvsrpaxcwxrv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="vurtsybstdbbtxtvaadfrrxxwdssrrar" Name="BRepBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetFaceAsBRep.pypsub</PyP>
        <Uuid>ueqtfftpxcedtfwvbspperepfcccvxct</Uuid>
        <Name>GetFaceAsBRep</Name>
        <Enabled>True</Enabled>
        <ID>acwpsabtdpqvtaebytvsduuqqtcwvrwx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="vurtsybstdbbtxtvaadfrrxxwdssrrar" Name="BRepBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>cdyqvbcyfxbvtwuyawybpftfxevaadsb</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="tyyacqwtdcettqaabyeubaavbsuvpeux" Name="LessResult" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="utysssacuutctfrdyqbcbvsrpaxcwxrv" Name="BRepFace" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="acwpsabtdpqvtaebytvsduuqqtcwvrwx" Name="BRepFace" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetFaceAsPolygon.pypsub</PyP>
        <Uuid>xvbdctpxwcsptdbfxpvqpdpevfsaaxsc</Uuid>
        <Name>GetFaceAsPolygon</Name>
        <Enabled>True</Enabled>
        <ID>xqypuwerdysytvdybrfrayesufcsbryu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="cdyqvbcyfxbvtwuyawybpftfxevaadsb" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeExtrudeAlongVector.pypsub</PyP>
        <Uuid>farcuwqrtwsstbseyuwssdfbrwvuetvx</Uuid>
        <Name>ExtrudeAlongVector</Name>
        <Enabled>True</Enabled>
        <ID>sqysuqvadqyptcsvybucxqrcxpcqqewr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ExtrusionVector">Vector3D(0.0, 0.0, -127.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToExtrude">
                <Link NodeId="xqypuwerdysytvdybrfrayesufcsbryu" Name="Face" />
            </Constraint>
            <Constraint Name="ExtrusionVector.Z">
                <Link NodeId="bxduxryfwxbytcxaxucbqxtpdectsyry" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>yyfwydpbqyaftabwyqqqeaqucdaqbsyt</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="ufvbvefdswystsbwxaxxsxwduawexcrt" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="sqysuqvadqyptcsvybucxqrcxpcqqewr" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>rtvbvdetqrsytbcdxubrvbbrttyspvsq</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="ayuypdyysxyvtquqbxwvuxxwxfqxxeft" Name="OutputObject" />
                <Link NodeId="crsdbcucbtqptvxaarapwfdaecdfqfww" Name="Object" />
                <Link NodeId="ppuqvcwryybbttssauwfvcfqypsbyvtp" Name="Object" />
                <Link NodeId="yyfwydpbqyaftabwyqqqeaqucdaqbsyt" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>wxbtsyweyesctqdxxwrepuqqxwrvbcvd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cpevfsurrvuttdbrbvabfrdesyvreaap" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>