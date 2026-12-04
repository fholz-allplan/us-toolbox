<?xml version="1.0" encoding="utf-8"?>
<Element>
    <Script>
        <Name>USToolbox\SessionLogger\SessionLogger.py</Name>
        <Title>Session Logger</Title>
        <Version>1.4</Version>
    </Script>
    <Page>
        <Name>Analysis</Name>
        <Text>Analysis</Text>
        <Parameter>
            <Name>JournalingReminder</Name>
            <Text></Text>
            <Value>Turn on log journaling in US Toolbox reactors</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>JournalLocationReminder</Name>
            <Text></Text>
            <Value>Journals found in prj\ElementsModificationsJournal</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>JournalFile</Name>
            <Text>Journal file 1</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>OpenFileDialog</ValueDialog>
            <FileFilter>Journal (*.txt;*.log)|*.txt;*.log|All files (*.*)|*.*|</FileFilter>
            <FileExtension>txt</FileExtension>
            <DefaultDirectories>etc|std|usr|prj</DefaultDirectories>
        </Parameter>
        <Parameter>
            <Name>JournalFile2</Name>
            <Text>Journal file 2</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>OpenFileDialog</ValueDialog>
            <FileFilter>Journal (*.txt;*.log)|*.txt;*.log|All files (*.*)|*.*|</FileFilter>
            <FileExtension>txt</FileExtension>
            <DefaultDirectories>etc|std|usr|prj</DefaultDirectories>
        </Parameter>
        <Parameter>
            <Name>JournalFile3</Name>
            <Text>Journal file 3</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>OpenFileDialog</ValueDialog>
            <FileFilter>Journal (*.txt;*.log)|*.txt;*.log|All files (*.*)|*.*|</FileFilter>
            <FileExtension>txt</FileExtension>
            <DefaultDirectories>etc|std|usr|prj</DefaultDirectories>
        </Parameter>
        <Parameter>
            <Name>JournalFile4</Name>
            <Text>Journal file 4</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>OpenFileDialog</ValueDialog>
            <FileFilter>Journal (*.txt;*.log)|*.txt;*.log|All files (*.*)|*.*|</FileFilter>
            <FileExtension>txt</FileExtension>
            <DefaultDirectories>etc|std|usr|prj</DefaultDirectories>
        </Parameter>
        <Parameter>
            <Name>JournalFile5</Name>
            <Text>Journal file 5</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>OpenFileDialog</ValueDialog>
            <FileFilter>Journal (*.txt;*.log)|*.txt;*.log|All files (*.*)|*.*|</FileFilter>
            <FileExtension>txt</FileExtension>
            <DefaultDirectories>etc|std|usr|prj</DefaultDirectories>
        </Parameter>
        <Parameter>
            <Name>OptionsExp</Name>
            <Text>Sessionization</Text>
            <ValueType>Expander</ValueType>
            <Parameter>
                <Name>SessionMode</Name>
                <Text>Split sessions by</Text>
                <Value>Start/Close + idle gap</Value>
                <ValueList>Start/Close events|Idle gap|Start/Close + idle gap</ValueList>
                <ValueType>StringComboBox</ValueType>
            </Parameter>
            <Parameter>
                <Name>IdleGapMinutes</Name>
                <Text>Idle gap (minutes)</Text>
                <Value>5</Value>
                <MinValue>1</MinValue>
                <ValueType>Integer</ValueType>
            </Parameter>
            <Parameter>
                <Name>MinSessionSeconds</Name>
                <Text>Ignore sessions shorter than (s)</Text>
                <Value>15</Value>
                <MinValue>0</MinValue>
                <ValueType>Integer</ValueType>
            </Parameter>
            <Parameter>
                <Name>RemoveDuplicates</Name>
                <Text>Remove duplicate flush entries</Text>
                <Value>True</Value>
                <ValueType>CheckBox</ValueType>
            </Parameter>
            <Parameter>
                <Name>OpenReport</Name>
                <Text>Open report after calculating</Text>
                <Value>False</Value>
                <ValueType>CheckBox</ValueType>
            </Parameter>
        </Parameter>
        <Parameter>
            <Name>ResultExp</Name>
            <Text>Result</Text>
            <ValueType>Expander</ValueType>
            <Parameter>
                <Name>ResultTotalTime</Name>
                <Text>Total time</Text>
                <Value>0:00:00</Value>
                <ValueType>String</ValueType>
                <Enable>False</Enable>
            </Parameter>
            <Parameter>
                <Name>ResultSessionCount</Name>
                <Text>Total sessions</Text>
                <Value>0</Value>
                <ValueType>Integer</ValueType>
                <Enable>False</Enable>
            </Parameter>
            <Parameter>
                <Name>ResultFirst</Name>
                <Text>First session start</Text>
                <Value>-</Value>
                <ValueType>String</ValueType>
                <Enable>False</Enable>
            </Parameter>
            <Parameter>
                <Name>ResultLast</Name>
                <Text>Last session end</Text>
                <Value>-</Value>
                <ValueType>String</ValueType>
                <Enable>False</Enable>
            </Parameter>
            <Parameter>
                <Name>ReportFile</Name>
                <Text>Report file</Text>
                <Value>-</Value>
                <ValueType>String</ValueType>
                <Enable>False</Enable>
            </Parameter>
        </Parameter>
        <Parameter>
            <Name>Sep0</Name>
            <ValueType>Separator</ValueType>
        </Parameter>
        <Parameter>
            <Name>CalculateButton</Name>
            <Text>Analyze journal</Text>
            <EventId>1001</EventId>
            <ValueType>Button</ValueType>
            <Value>Calculate</Value>
        </Parameter>
    </Page>
</Element>
