<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="2" Text="Tab name">
            <Expander TextId="8" Text="Bar properties">
                <Node ID="devaxxfdsqvxtrcexrcsupvbbpdfxdce" />
            </Expander>
            <Expander TextId="9" Text="Geometry">
                <Node ID="uvwqtrfavptetuypbafqqfqafeftcarv" />
                <Node ID="fyurxwqqsqfwttcqbyqvadswxudaxcef" />
                <Node ID="uafdcawstwqptyyabfdyyrttcsctwcfq" />
            </Expander>
            <Expander TextId="10" Text="Parametric retention">
                <Node ID="babxfqdercfqttpxxwbbpxfwxdyuuvqr" />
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
        <SubElements>Tension bar.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Reinforcement\ReinforcementProperties\NodeReinforcementShapeBarProperties.pypsub</PyP>
        <Uuid>watputvtwufstuecaefydyywttsscury</Uuid>
        <Name>ReinforcementShapeBarProperties</Name>
        <Enabled>True</Enabled>
        <ID>devaxxfdsqvxtrcexrcsupvbbpdfxdce</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;out to out</Name>
        <Enabled>True</Enabled>
        <ID>uvwqtrfavptetuypbafqqfqafeftcarv</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Out-to-out">190.5</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bar length</Name>
        <Enabled>True</Enabled>
        <ID>fyurxwqqsqfwttcqbyqvadswxudaxcef</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Bar length">1041.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;fudge length</Name>
        <Enabled>True</Enabled>
        <ID>uafdcawstwqptyyabfdyyrttcsctwcfq</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Fudge length" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;create linker cube</Name>
        <Enabled>True</Enabled>
        <ID>babxfqdercfqttpxxwbbpxfwxdyuuvqr</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Create linker cube">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>ceeqxyeqpbuttcvbyrwsteaqeabuwxxt</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uvwqtrfavptetuypbafqqfqafeftcarv" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>xvspfuqfvcaqtpedybqrctrccwsaxbxe</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ceeqxyeqpbuttcvbyrwsteaqeabuwxxt" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>uuxvtvxdqtswtvpfydsfqaquavtydsct</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(shape):
    return shape.diameter * shape.bending_roller + 5.</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="devaxxfdsqvxtrcexrcsupvbbpdfxdce" Name="ReinforcementShapeBarProperties" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>faswdbutwywrtcqeaxedyvcxurtcyfts</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(shape):
    return shape.diameter * 1.5</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="devaxxfdsqvxtrcexrcsupvbbpdfxdce" Name="ReinforcementShapeBarProperties" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassSubtraction.pypsub</PyP>
        <Uuid>stfpvdrquyestwdsyxturvbwqwbvbayp</Uuid>
        <Name>MassSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>wwrpswyebydftaxbbxbsdspcxrepvwsv</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="fyurxwqqsqfwttcqbyqvadswxudaxcef" Name="Length" />
            </Constraint>
            <Constraint Name="SubtractionValues">
                <Link NodeId="uuxvtvxdqtswtvpfydsfqaquavtydsct" Name="Result" />
                <Link NodeId="faswdbutwywrtcqeaxedyvcxurtcyfts" Name="Result" />
                <Link NodeId="uafdcawstwqptyyabfdyyrttcsctwcfq" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>xeurevubeaxytuvwycbtacxbvdurrarw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wwrpswyebydftaxbbxbsdspcxrepvwsv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>cbdtvucstedrtxyyacedqvffxvryeaca</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uuxvtvxdqtswtvpfydsfqaquavtydsct" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>cvvyrprxtepdtabvbuawdcbsdvdrfude</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ceeqxyeqpbuttcvbyrwsteaqeabuwxxt" Name="Result" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="cbdtvucstedrtxyyacedqvffxvryeaca" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionXY.pypsub</PyP>
        <Uuid>cvdedyqdqrfetpsuarpeeqrytcfrptfp</Uuid>
        <Name>FunctionXY</Name>
        <Enabled>True</Enabled>
        <ID>uwbqyqccapbqtvwfavyevvyerpqabpty</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">sqrt(x*x-y*y)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xeurevubeaxytuvwycbtacxbvdurrarw" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="cvvyrprxtepdtabvbuawdcbsdvdrfude" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>pfuubcrsycqrtpqxydyveuaxcrxbtvrq</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uwbqyqccapbqtvwfavyevvyerpqabpty" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>atwqqxrtfqsftqftbbwrsfdatqtsqyxw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xvspfuqfvcaqtpedybqrctrccwsaxbxe" Name="Result" />
            </Constraint>
            <Constraint Name="Z">
                <Link NodeId="pfuubcrsycqrtpqxydyveuaxcrxbtvrq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>xvyfxvfctvvvtuyabppwqcebvrtbutdc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cbdtvucstedrtxyyacedqvffxvryeaca" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>dspdreryaqfpteeyarfxpdrxccdtecsw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xvyfxvfctvvvtuyabppwqcebvrtbutdc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>afatpysqbcxetfqabdpfttcqbyqxqvpq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="cbdtvucstedrtxyyacedqvffxvryeaca" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>prwuyxesaerwtbtxardsuqpywecxcbea</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="ceeqxyeqpbuttcvbyrwsteaqeabuwxxt" Name="Result" />
            </Constraint>
            <Constraint Name="Z">
                <Link NodeId="pfuubcrsycqrtpqxydyveuaxcrxbtvrq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>vsrpvvcyfvbsterbycaeveyaacaewpse</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="atwqqxrtfqsftqftbbwrsfdatqtsqyxw" Name="Point" />
                <Link NodeId="dspdreryaqfpteeyarfxpdrxccdtecsw" Name="Point" />
                <Link NodeId="afatpysqbcxetfqabdpfttcqbyqxqvpq" Name="Point" />
                <Link NodeId="prwuyxesaerwtbtxardsuqpywecxcbea" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Reinforcement\BarShape\NodeBarsByPolyline.pypsub</PyP>
        <Uuid>uyapcxtssveqtwbpxsuqdrfbpbdrcxev</Uuid>
        <Name>BarsByPolyline</Name>
        <Enabled>True</Enabled>
        <ID>yxttwwuabpeytdxxxuyqcuepsxvuuppf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Polyline">
                <Link NodeId="vsrpvvcyfvbsterbycaeveyaacaewpse" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>qbcsfeevudxetqaqbcvwsbyuwwvbftqr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(shape, new_props):
    shape.Diameter = new_props.diameter
    shape.SteelGrade = new_props.steel_grade    
    for pin in shape.BendingRoller:
        pin = new_props.bending_roller 
    return shape</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="yxttwwuabpeytdxxxuyqcuepsxvuuppf" Name="Bars" />
                <Link NodeId="devaxxfdsqvxtrcexrcsupvbbpdfxdce" Name="ReinforcementShapeBarProperties" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Reinforcement\BarPlacement\NodeBarPlacementByCount.pypsub</PyP>
        <Uuid>fqqapuerqfqcturbypswddfwvffsadrd</Uuid>
        <Name>BarPlacementByCount</Name>
        <Enabled>True</Enabled>
        <ID>bttpxbcastfytybcawteebebaacpbsuf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementStartPoint">Point3D(0.0, -304.8, 0.0)</DefaultValue>
            <DefaultValue Name="PlacementEndPoint">Point3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="BarCount">3</DefaultValue>
            <DefaultValue Name="RemoveCountLeft">1</DefaultValue>
            <DefaultValue Name="RemoveCountRight">1</DefaultValue>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="BendingShape">
                <Link NodeId="qbcsfeevudxetqaqbcvwsbyuwwvbftqr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>ucafcaxyxtxtttpbaycfwptcywwaudtu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Length">12.7</DefaultValue>
            <DefaultValue Name="Width">12.7</DefaultValue>
            <DefaultValue Name="Height">12.7</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>ccefavctqwvwtbbfatqsyerdxxtptpda</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="babxfqdercfqttpxxwbbpxfwxdyuuvqr" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ucafcaxyxtxtttpbaycfwptcywwaudtu" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeHelpConstructionFormat.pypsub</PyP>
        <Uuid>2d459934-6868-498a-b39e-08003d2acc65</Uuid>
        <Name>HelpConstructionFormat</Name>
        <Enabled>True</Enabled>
        <ID>pfqxscpfryydtaxsawxqsdsevwyptyqf</ID>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="ccefavctqwvwtbbfatqsyerdxxtptpda" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>